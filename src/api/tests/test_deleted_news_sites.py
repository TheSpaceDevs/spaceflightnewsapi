"""Items of a deleted news site stay hidden, even when an editor un-deletes one of them."""

import pytest
from django.test.client import Client
from graphql_relay import to_global_id

from api.models import Article, Blog, NewsSite, Report

MODELS = [(Article, "articles", "allArticles"), (Blog, "blogs", "allBlogs"), (Report, "reports", "allReports")]


@pytest.fixture
def items() -> dict[str, NewsSite]:
    sites = {"kept": NewsSite.objects.create(name="Kept"), "deleted": NewsSite.objects.create(name="Deleted")}
    for model, _, _ in MODELS:
        for name, news_site in sites.items():
            model.objects.create(
                title=name,
                url=f"https://example.com/{model.__name__}/{name}",
                image_url="https://example.com/image.png",
                news_site=news_site,
                published_at="2021-01-01T00:00:00Z",
            )
    sites["deleted"].delete()
    # Un-deleted by hand, while its news site stays deleted.
    for model, _, _ in MODELS:
        model.objects.filter(news_site=sites["deleted"]).update(is_deleted=False)
    return sites


@pytest.mark.django_db
@pytest.mark.parametrize(("model", "endpoint", "field"), MODELS)
class TestItemsOfDeletedNewsSites:
    def test_hidden_from_rest_list(self, client: Client, items: dict, model: type, endpoint: str, field: str) -> None:
        results = client.get(f"/v4/{endpoint}/").json()["results"]

        assert [result["title"] for result in results] == ["kept"]

    def test_hidden_from_rest_detail(self, client: Client, items: dict, model: type, endpoint: str, field: str) -> None:
        item = model.objects.get(news_site=items["deleted"])

        assert client.get(f"/v4/{endpoint}/{item.pk}/").status_code == 404

    def test_hidden_from_graphql(self, client: Client, items: dict, model: type, endpoint: str, field: str) -> None:
        item = model.objects.get(news_site=items["deleted"])
        node = model.__name__.lower()
        global_id = to_global_id(f"{model.__name__}Type", item.pk)
        query = f'{{ {field} {{ edges {{ node {{ title }} }} }} {node}(id: "{global_id}") {{ title }} }}'

        data = client.post("/v4/graphql/", {"query": query}, content_type="application/json").json()["data"]

        assert [edge["node"]["title"] for edge in data[field]["edges"]] == ["kept"]
        assert data[node] is None
