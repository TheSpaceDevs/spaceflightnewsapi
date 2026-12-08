"""Deleting anything only marks it as deleted, and the API hides what is deleted."""

from typing import Any
from uuid import uuid4

import pytest
from django.core.cache import cache
from django.db import models
from django.test.client import Client

from api.models import Article, Author, Event, Launch, NewsSite, Provider, Socials


def _create(model: type[models.Model]) -> Any:
    provider = Provider.objects.create(name="Provider")
    match model:
        case _ if model is Provider:
            return provider
        case _ if model is Launch:
            return Launch.objects.create(launch_id=uuid4(), name="Launch", provider=provider)
        case _ if model is Event:
            return Event.objects.create(event_id=1, name="Event", provider=provider)
        case _ if model is Socials:
            return Socials.objects.create(name="Socials")
        case _:
            return Author.objects.create(name="Author")


@pytest.mark.django_db
@pytest.mark.parametrize("bulk", [False, True])
@pytest.mark.parametrize("model", [Author, Socials, Event, Launch, Provider])
def test_admin_delete_is_a_soft_delete(admin_client: Client, model: type[models.Model], bulk: bool) -> None:
    obj = _create(model)
    url = f"/admin/api/{model._meta.model_name}/"

    if bulk:
        response = admin_client.post(url, {"action": "delete_selected", "_selected_action": [obj.pk], "post": "yes"})
    else:
        response = admin_client.post(f"{url}{obj.pk}/delete/", {"post": "yes"})

    assert response.status_code == 302
    assert model._default_manager.get(pk=obj.pk).is_deleted  # type: ignore[attr-defined]


@pytest.mark.django_db
def test_deleting_a_provider_marks_its_launches_and_events() -> None:
    launch = _create(Launch)
    event = Event.objects.create(event_id=2, name="Event", provider=launch.provider)
    other = _create(Launch)

    launch.provider.delete()

    assert Launch.objects.get(pk=launch.pk).is_deleted
    assert Event.objects.get(pk=event.pk).is_deleted
    assert not Launch.objects.get(pk=other.pk).is_deleted


@pytest.mark.django_db
def test_deleting_socials_keeps_the_author() -> None:
    # A real delete cascaded to the authors.
    socials = Socials.objects.create(name="Socials", x="https://x.com/author")
    author = Author.objects.create(name="Author", socials=socials)

    socials.delete()

    assert Author.objects.get(pk=author.pk).socials == socials


@pytest.fixture
def article() -> Article:
    """An article with a kept and a deleted launch, event and author, by an author whose socials are deleted."""
    provider = Provider.objects.create(name="Provider")
    article = Article.objects.create(
        title="Article",
        url="https://example.com/article",
        image_url="https://example.com/article.png",
        news_site=NewsSite.objects.create(name="News Site"),
        published_at="2021-01-01T00:00:00Z",
    )
    for name in ("kept", "deleted"):
        article.launches.add(Launch.objects.create(launch_id=uuid4(), name=name, provider=provider))
        article.events.add(Event.objects.create(event_id=len(name), name=name, provider=provider))
        socials = Socials.objects.create(name=name, x=f"https://x.com/{name}")
        article.authors.add(Author.objects.create(name=name, socials=socials))
    for model in (Launch, Event, Author):
        model.objects.get(name="deleted").delete()  # type: ignore[attr-defined]
    Socials.objects.get(name="kept").delete()
    return article


@pytest.mark.django_db
class TestDeletedRelationsAreHidden:
    @pytest.mark.parametrize("url", ["/v4/articles/", "/v4/articles/{pk}/"])
    def test_rest(self, client: Client, article: Article, url: str) -> None:
        data = client.get(url.format(pk=article.pk)).json()
        result = data["results"][0] if "results" in data else data
        launch, event = Launch.objects.get(name="kept"), Event.objects.get(name="kept")

        assert [item["launch_id"] for item in result["launches"]] == [str(launch.launch_id)]
        assert [item["event_id"] for item in result["events"]] == [event.event_id]
        # The kept author's socials are deleted.
        assert result["authors"] == [{"name": "kept", "socials": None}]

    def test_graphql(self, client: Client, article: Article) -> None:
        query = (
            "{ allArticles { edges { node { "
            "launches { edges { node { name } } } events { edges { node { name } } } } } } }"
        )

        data = client.post("/v4/graphql/", {"query": query}, content_type="application/json").json()["data"]
        node = data["allArticles"]["edges"][0]["node"]

        assert [edge["node"]["name"] for edge in node["launches"]["edges"]] == ["kept"]
        assert [edge["node"]["name"] for edge in node["events"]["edges"]] == ["kept"]

    @pytest.mark.parametrize(
        ("relation", "model", "id_field"), [("launch", Launch, "launch_id"), ("event", Event, "event_id")]
    )
    def test_filters(self, client: Client, article: Article, relation: str, model: type, id_field: str) -> None:
        def count(query: str) -> int:
            return client.get(f"/v4/articles/?{query}").json()["count"]

        kept, deleted = (getattr(model.objects.get(name=name), id_field) for name in ("kept", "deleted"))

        assert count(f"{relation}={kept}") == 1
        assert count(f"{relation}={deleted}") == 0
        assert count(f"has_{relation}=true") == 1

        # Without its kept launch or event, the article only has a deleted one left.
        model.objects.get(name="kept").delete()
        # The same URL would otherwise be served from the response cache.
        cache.clear()

        assert count(f"has_{relation}=true") == 0
        assert count(f"has_{relation}=false") == 1
