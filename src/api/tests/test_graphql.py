"""Tests the limits on the GraphQL endpoint."""

from typing import Any

import pytest
from django.test.client import Client
from graphql import get_introspection_query
from graphql_relay import offset_to_cursor
from rest_framework.throttling import AnonRateThrottle

from snapy.schema import schema


def _post(client: Client, query: str) -> tuple[int, dict[str, Any]]:
    response = client.post("/v4/graphql/", {"query": query}, content_type="application/json")
    return response.status_code, response.json()


@pytest.mark.django_db
class TestGraphQLLimits:
    @pytest.mark.parametrize(
        "query",
        [
            "{ allArticles(first: 10) { pageInfo { hasNextPage endCursor } edges { node { title } } } }",
            "{ allBlogs(first: 10) { edges { node { title newsSite { name } } } } }",
            "{ allReports(first: 10) { edges { node { title newsSite { name } } } } }",
            "{ allArticles(first: 10) { edges { node { title "
            "launches { edges { node { launchId name } } } events { edges { node { eventId name } } } } } } }",
        ],
    )
    def test_typical_queries_are_allowed(self, client: Client, query: str) -> None:
        status, body = _post(client, query)

        assert status == 200
        assert "errors" not in body

    def test_deeper_queries_are_rejected(self, client: Client) -> None:
        # Without reverse relations no valid query is this deep, but the limit guards against future schema changes,
        # as every extra level of nesting multiplies the number of database queries.
        status, body = _post(
            client, "{ allArticles(first: 10) { edges { node { launches { edges { node { launchId { a } } } } } } } }"
        )

        assert status == 400
        assert any("exceeds maximum operation depth of 6" in error["message"] for error in body["errors"])

    def test_introspection_is_allowed(self, client: Client) -> None:
        # GraphiQL and other tools load the schema with this (deeply nested) query.
        status, body = _post(client, get_introspection_query())

        assert status == 200
        assert "errors" not in body

    @pytest.mark.parametrize("type_name", ["LaunchType", "EventType", "NewsSiteType"])
    def test_no_reverse_relations(self, type_name: str) -> None:
        fields = schema.graphql_schema.type_map[type_name].fields  # type: ignore[union-attr]

        assert not {"articleSet", "blogSet", "reportSet"} & set(fields)

    @pytest.mark.parametrize("type_name", ["ArticleType", "BlogType", "ReportType"])
    def test_internal_fields_are_hidden(self, type_name: str) -> None:
        fields = schema.graphql_schema.type_map[type_name].fields  # type: ignore[union-attr]

        assert not {"audited", "isDeleted"} & set(fields)

    @pytest.mark.parametrize(
        "arguments",
        ["first: 10, offset: 20", "first: 10, offset: 10000", f'last: 10, before: "{offset_to_cursor(50)}"'],
    )
    def test_pages_near_the_start_are_allowed(self, client: Client, arguments: str) -> None:
        status, body = _post(client, f"{{ allArticles({arguments}) {{ edges {{ node {{ title }} }} }} }}")

        assert status == 200
        assert "errors" not in body

    @pytest.mark.parametrize(
        "arguments",
        [
            "first: 10, offset: 10001",
            f'first: 10, after: "{offset_to_cursor(20000)}"',
            f'last: 10, before: "{offset_to_cursor(20000)}"',
            "last: 10",
        ],
    )
    @pytest.mark.parametrize("field", ["allArticles", "allBlogs", "allReports"])
    def test_deep_pages_are_rejected(self, client: Client, field: str, arguments: str) -> None:
        # The database reads every row it skips, so these would scan (almost) the whole table.
        status, body = _post(client, f"{{ {field}({arguments}) {{ edges {{ node {{ title }} }} }} }}")

        assert status == 200
        assert body["data"][field] is None
        assert body["errors"]


@pytest.mark.django_db
def test_graphql_is_throttled_like_the_rest_api(client: Client, settings: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    settings.REST_FRAMEWORK = {
        **settings.REST_FRAMEWORK,
        "DEFAULT_THROTTLE_CLASSES": ["rest_framework.throttling.AnonRateThrottle"],
    }
    # The throttle reads its rates once, when DRF is imported.
    monkeypatch.setattr(AnonRateThrottle, "THROTTLE_RATES", {"anon": "2/minute"})
    query = "{ allArticles(first: 1) { edges { node { title } } } }"

    assert [_post(client, query)[0] for _ in range(2)] == [200, 200]
    response = client.post("/v4/graphql/", {"query": query}, content_type="application/json")
    assert response.status_code == 429
    assert int(response["Retry-After"]) > 0
