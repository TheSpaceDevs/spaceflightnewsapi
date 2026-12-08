"""Tests the data migrations that change rows in production."""

import pytest
from django.db import connection
from django.db.migrations.executor import MigrationExecutor


@pytest.mark.django_db(transaction=True)
def test_duplicate_reports_are_removed_before_url_becomes_unique() -> None:
    executor = MigrationExecutor(connection)
    executor.migrate([("api", "0014_soft_delete_all_models")])
    apps = executor.loader.project_state([("api", "0014_soft_delete_all_models")]).apps
    news_site = apps.get_model("api", "NewsSite").objects.create(name="ESA")
    report = apps.get_model("api", "Report")
    fields = {"title": "R", "image_url": "https://example.com/r.png", "news_site": news_site}
    fields |= {"published_at": "2024-01-01T00:00:00Z"}
    report.objects.create(url="https://example.com/dup", is_deleted=True, **fields)
    visible = report.objects.create(url="https://example.com/dup", **fields)
    report.objects.create(url="https://example.com/dup", **fields)
    single = report.objects.create(url="https://example.com/single", **fields)

    executor = MigrationExecutor(connection)
    executor.migrate([("api", "0016_report_unique_url")])

    remaining = executor.loader.project_state([("api", "0016_report_unique_url")]).apps.get_model("api", "Report")
    assert set(remaining.objects.values_list("id", flat=True)) == {visible.id, single.id}
