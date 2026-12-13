"""Tests importing launches and events from Launch Library 2."""

from collections.abc import Callable
from datetime import UTC, datetime
from typing import Any
from uuid import UUID

import httpx
import pytest
from django.db import connection
from django.test.utils import CaptureQueriesContext

from api.models import Event, Launch, Provider
from importer.management.commands._launch_events import fetch_events, fetch_launches

LL2_URL = "https://ll.example.com/2.3.0"


class FakeLaunchLibrary:
    """Filters, sorts and pages `items` like LL2 does, and records the requests made."""

    def __init__(self, items: list[dict[str, Any]], on_request: Callable[[int], None] | None = None) -> None:
        self.items = items
        self.on_request = on_request
        self.requests: list[httpx.Request] = []

    def handler(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        assert len(self.requests) < 20, "the import keeps requesting the same page"
        if self.on_request:
            self.on_request(len(self.requests))
        params = request.url.params
        since = datetime.fromisoformat(params["last_updated__gte"]) if "last_updated__gte" in params else None
        matching = sorted(
            (item for item in self.items if since is None or datetime.fromisoformat(item["last_updated"]) >= since),
            key=lambda item: datetime.fromisoformat(item["last_updated"]),
        )
        offset, limit = int(params.get("offset", 0)), int(params["limit"])
        more = offset + limit < len(matching)
        next_url = str(request.url.copy_merge_params({"offset": offset + limit})) if more else None
        results = matching[offset : offset + limit]
        return httpx.Response(200, json={"count": len(matching), "next": next_url, "previous": None, "results": results})

    def client(self) -> httpx.Client:
        return httpx.Client(base_url=LL2_URL, transport=httpx.MockTransport(self.handler))


def _launch(i: int, name: str, last_updated: str) -> dict[str, Any]:
    return {"id": str(UUID(int=i)), "name": name, "last_updated": last_updated}


def _event(i: int, name: str, last_updated: str) -> dict[str, Any]:
    return {"id": i, "name": name, "last_updated": last_updated}


# endpoint: (fetch function, model, id field, result factory, id converter)
ENDPOINTS: dict[str, tuple[Callable[..., None], Any, str, Callable[..., dict[str, Any]], Callable[[int], Any]]] = {
    "launches": (fetch_launches, Launch, "launch_id", _launch, lambda i: UUID(int=i)),
    "events": (fetch_events, Event, "event_id", _event, lambda i: i),
}


@pytest.fixture(autouse=True)
def small_pages(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("importer.management.commands._launch_events.PAGE_SIZE", 2)


@pytest.fixture
def provider() -> Provider:
    return Provider.objects.create(name="Launch Library 2")


@pytest.mark.django_db
@pytest.mark.parametrize("endpoint", ENDPOINTS)
class TestLaunchLibraryImport:
    def test_first_import_fetches_everything(self, provider: Provider, endpoint: str) -> None:
        fetch, model, id_field, result, to_id = ENDPOINTS[endpoint]
        ll2 = FakeLaunchLibrary(
            [
                result(1, "One", "2026-01-01T00:00:00Z"),
                result(2, "Two", "2026-01-02T00:00:00Z"),
                result(3, "Three", "2026-01-03T00:00:00Z"),
            ]
        )

        fetch(client=ll2.client())

        first = ll2.requests[0].url
        assert first.path == f"/2.3.0/{endpoint}/"
        assert first.params["ordering"] == "last_updated"
        assert "last_updated__gte" not in first.params
        assert ll2.requests[1].url.params["last_updated__gte"] == "2026-01-02T00:00:00+00:00"
        assert "offset" not in ll2.requests[1].url.params

        items = {getattr(item, id_field): item for item in model.objects.all()}
        assert set(items) == {to_id(1), to_id(2), to_id(3)}
        assert items[to_id(3)].name == "Three"
        assert items[to_id(3)].last_updated == datetime(2026, 1, 3, tzinfo=UTC)
        assert items[to_id(3)].provider == provider

    def test_later_import_only_fetches_updates(self, provider: Provider, endpoint: str) -> None:
        fetch, model, id_field, result, to_id = ENDPOINTS[endpoint]
        for i, last_updated in ((1, datetime(2026, 1, 1, tzinfo=UTC)), (2, datetime(2026, 1, 5, tzinfo=UTC))):
            model.objects.create(**{id_field: to_id(i)}, name=f"Old {i}", provider=provider, last_updated=last_updated)
        ll2 = FakeLaunchLibrary(
            [
                result(1, "Old 1", "2026-01-01T00:00:00Z"),
                result(2, "Renamed", "2026-01-06T00:00:00Z"),
                result(3, "New", "2026-01-07T00:00:00Z"),
            ]
        )

        fetch(client=ll2.client())

        assert ll2.requests[0].url.params["last_updated__gte"] == "2026-01-05T00:00:00+00:00"
        names = {getattr(item, id_field): item.name for item in model.objects.all()}
        assert names == {to_id(1): "Old 1", to_id(2): "Renamed", to_id(3): "New"}

    def test_full_import_ignores_previous_updates(self, provider: Provider, endpoint: str) -> None:
        fetch, model, id_field, result, to_id = ENDPOINTS[endpoint]
        model.objects.create(
            **{id_field: to_id(1)}, name="Old", provider=provider, last_updated=datetime(2026, 1, 5, tzinfo=UTC)
        )
        ll2 = FakeLaunchLibrary([result(1, "One", "2026-01-01T00:00:00Z")])

        fetch(client=ll2.client(), full=True)

        assert "last_updated__gte" not in ll2.requests[0].url.params
        assert model.objects.get().name == "One"

    def test_queries_per_page_are_constant(self, provider: Provider, endpoint: str) -> None:
        fetch, _, _, result, _ = ENDPOINTS[endpoint]
        ll2 = FakeLaunchLibrary([result(i, f"Item {i}", f"2026-01-{i:02}T00:00:00Z") for i in range(1, 6)])

        with CaptureQueriesContext(connection) as queries:
            fetch(client=ll2.client())

        # Provider, latest update and one upsert per page.
        assert len(queries) == 2 + len(ll2.requests)

    def test_item_updated_during_import_does_not_hide_others(self, provider: Provider, endpoint: str) -> None:
        fetch, model, id_field, result, to_id = ENDPOINTS[endpoint]
        items = [result(i, f"Item {i}", f"2026-01-0{i}T00:00:00Z") for i in range(1, 6)]

        def update_first_item(request_number: int) -> None:
            if request_number == 2:
                items[0]["last_updated"] = "2026-01-09T00:00:00Z"

        fetch(client=FakeLaunchLibrary(items, on_request=update_first_item).client())

        stored = {getattr(item, id_field): item.last_updated for item in model.objects.all()}
        assert set(stored) == {to_id(i) for i in range(1, 6)}
        assert stored[to_id(1)] == datetime(2026, 1, 9, tzinfo=UTC)

    def test_full_page_with_one_timestamp_is_paged_past(self, provider: Provider, endpoint: str) -> None:
        fetch, model, _, result, _ = ENDPOINTS[endpoint]
        ll2 = FakeLaunchLibrary([result(i, f"Item {i}", "2026-01-01T00:00:00Z") for i in range(1, 6)])

        fetch(client=ll2.client())

        assert model.objects.count() == 5

    def test_missing_provider(self, endpoint: str) -> None:
        fetch, *_ = ENDPOINTS[endpoint]

        with pytest.raises(ValueError, match="Launch Library 2 provider does not exist"):
            fetch(client=FakeLaunchLibrary([]).client())

    def test_deleted_provider(self, provider: Provider, endpoint: str) -> None:
        fetch, *_ = ENDPOINTS[endpoint]
        provider.delete()

        with pytest.raises(ValueError, match="is deleted"):
            fetch(client=FakeLaunchLibrary([]).client())
