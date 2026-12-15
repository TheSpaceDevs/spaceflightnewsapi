"""Tests the admin pages that have custom behaviour."""

import importlib
from collections.abc import Iterator
from typing import Any
from uuid import uuid4

import pytest
from django.db import connection
from django.test.client import Client
from django.test.utils import CaptureQueriesContext
from django.urls import clear_url_caches

import snapy.urls
from api.models import Article, Author, Blog, Event, Launch, NewsSite, Provider, Report

FILTERS = ["launches", "events", "authors"]


@pytest.fixture
def related_items() -> dict[str, list]:
    """Two news items per model, each linked to its own launch, event and author."""
    provider = Provider.objects.create(name="Launch Library 2")
    news_site = NewsSite.objects.create(name="News Site")
    related: dict[str, list] = {"launches": [], "events": [], "authors": [], "articles": [], "blogs": []}

    for i in range(2):
        related["launches"].append(Launch.objects.create(launch_id=uuid4(), name=f"Launch {i}", provider=provider))
        related["events"].append(Event.objects.create(event_id=i, name=f"Event {i}", provider=provider))
        related["authors"].append(Author.objects.create(name=f"Author {i}"))

    for model, key in ((Article, "articles"), (Blog, "blogs")):
        for i in range(2):
            item = model.objects.create(
                title=f"{model.__name__} {i}",
                summary=f"Summary {i}",
                url=f"https://example.com/{key}/{i}",
                image_url=f"https://example.com/{i}.png",
                news_site=news_site,
                published_at="2021-01-01T00:00:00Z",
            )
            item.launches.add(related["launches"][i])
            item.events.add(related["events"][i])
            item.authors.add(related["authors"][i])
            related[key].append(item)

    return related


@pytest.mark.django_db
class TestNewsItemAdminFilters:
    @pytest.mark.parametrize("model", ["article", "blog"])
    @pytest.mark.parametrize("relation", FILTERS)
    def test_filter_on_related_item(
        self, admin_client: Client, related_items: dict[str, list], model: str, relation: str
    ) -> None:
        selected = related_items[relation][1]

        response = admin_client.get(f"/admin/api/{model}/", {f"{relation}__id__exact": selected.pk})

        assert response.status_code == 200
        assert list(response.context["cl"].result_list) == [related_items[f"{model}s"][1]]
        # The selected item is shown as the filter's current choice.
        assert str(selected) in response.content.decode()


def _create_news_items(model: type[Article] | type[Blog], count: int, author_name: str = "Author") -> None:
    """Creates news items that each have their own launch, event and two authors."""
    provider, _ = Provider.objects.get_or_create(name="Launch Library 2")
    news_site, _ = NewsSite.objects.get_or_create(name="News Site")
    start = model.objects.count()

    for i in range(start, start + count):
        item = model.objects.create(
            title=f"{model.__name__} {i}",
            summary=f"Summary {i}",
            url=f"https://example.com/{model.__name__}/{i}",
            image_url=f"https://example.com/{i}.png",
            news_site=news_site,
            published_at="2021-01-01T00:00:00Z",
        )
        item.launches.add(Launch.objects.create(launch_id=uuid4(), name=f"Launch {i}", provider=provider))
        item.events.add(
            Event.objects.create(event_id=1000 * len(model.__name__) + i, name=f"Event {i}", provider=provider)
        )
        item.authors.add(Author.objects.create(name=f"{author_name} {i}"), Author.objects.create(name=f"Co-author {i}"))


@pytest.mark.django_db
@pytest.mark.parametrize("model", [Article, Blog])
class TestNewsItemAdminChangelist:
    def test_query_count_does_not_grow_with_rows(
        self, admin_client: Client, django_assert_num_queries: Any, model: type[Article] | type[Blog]
    ) -> None:
        url = f"/admin/api/{model._meta.model_name}/"
        _create_news_items(model, 2)
        with CaptureQueriesContext(connection) as few:
            assert admin_client.get(url).status_code == 200

        _create_news_items(model, 20)
        with django_assert_num_queries(len(few.captured_queries)):
            assert admin_client.get(url).status_code == 200

    def test_author_names_are_escaped(self, admin_client: Client, model: type[Article] | type[Blog]) -> None:
        _create_news_items(model, 1, author_name="<script>alert(1)</script>")

        content = admin_client.get(f"/admin/api/{model._meta.model_name}/").content.decode()

        assert "<script>alert(1)</script>" not in content
        assert "&lt;script&gt;alert(1)&lt;/script&gt; 0" in content


@pytest.mark.django_db
@pytest.mark.parametrize("model", [Article, Blog, Report])
def test_bulk_delete_is_a_soft_delete(admin_client: Client, model: type[Article] | type[Blog] | type[Report]) -> None:
    news_site = NewsSite.objects.create(name="News Site")
    items = [
        model.objects.create(
            title=f"Item {i}",
            url=f"https://example.com/{i}",
            image_url=f"https://example.com/{i}.png",
            news_site=news_site,
            published_at="2021-01-01T00:00:00Z",
        )
        for i in range(3)
    ]
    author = Author.objects.create(name="Author")
    items[0].authors.add(author)
    selected = [item.pk for item in items[:2]]

    response = admin_client.post(
        f"/admin/api/{model._meta.model_name}/",
        {"action": "delete_selected", "_selected_action": selected, "post": "yes"},
    )

    assert response.status_code == 302
    assert model.objects.count() == 3
    assert set(model.objects.filter(is_deleted=True).values_list("pk", flat=True)) == set(selected)
    assert list(items[0].authors.all()) == [author]
    if model is not Report:
        assert set(model.objects.filter(audited=True).values_list("pk", flat=True)) == set(selected)


@pytest.mark.django_db
@pytest.mark.parametrize("model", [Article, Blog])
def test_deleting_one_item_marks_it_audited(admin_client: Client, model: type[Article] | type[Blog]) -> None:
    item = model.objects.create(
        title="Item",
        url="https://example.com/item",
        image_url="https://example.com/item.png",
        news_site=NewsSite.objects.create(name="News Site"),
        published_at="2021-01-01T00:00:00Z",
    )

    response = admin_client.post(f"/admin/api/{model._meta.model_name}/{item.pk}/delete/", {"post": "yes"})

    assert response.status_code == 302
    item.refresh_from_db()
    assert item.is_deleted
    assert item.audited


@pytest.mark.django_db
@pytest.mark.parametrize("bulk", [False, True])
def test_deleting_a_news_site_is_a_soft_delete(admin_client: Client, bulk: bool) -> None:
    deleted, kept = NewsSite.objects.create(name="Deleted"), NewsSite.objects.create(name="Kept")
    for model in (Article, Blog, Report):
        for news_site in (deleted, kept):
            model.objects.create(
                title=f"{model.__name__} of {news_site}",
                url=f"https://example.com/{model.__name__}/{news_site}",
                image_url="https://example.com/image.png",
                news_site=news_site,
                published_at="2021-01-01T00:00:00Z",
            )

    if bulk:
        data = {"action": "delete_selected", "_selected_action": [deleted.pk], "post": "yes"}
        response = admin_client.post("/admin/api/newssite/", data)
    else:
        response = admin_client.post(f"/admin/api/newssite/{deleted.pk}/delete/", {"post": "yes"})

    assert response.status_code == 302
    assert list(NewsSite.objects.filter(is_deleted=True)) == [deleted]
    for model in (Article, Blog, Report):
        assert model.objects.count() == 2
        assert list(model.objects.filter(is_deleted=True).values_list("news_site", flat=True)) == [deleted.pk]


@pytest.fixture
def admin_disabled(settings: Any) -> Iterator[None]:
    settings.ADMIN_ENABLED = False
    importlib.reload(snapy.urls)
    clear_url_caches()
    yield
    settings.ADMIN_ENABLED = True
    importlib.reload(snapy.urls)
    clear_url_caches()


@pytest.mark.django_db
@pytest.mark.usefixtures("admin_disabled")
def test_api_pods_can_turn_the_admin_off(admin_client: Client) -> None:
    assert admin_client.get("/admin/").status_code == 404
    assert admin_client.get("/v4/jet/model_lookup/").status_code == 404
    assert admin_client.get("/v4/articles/").status_code == 200
