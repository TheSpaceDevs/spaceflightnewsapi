"""Tests importing news items from the harvester's sources."""

from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any

import pytest
from harvester.schemas import ArticleSchema, BlogSchema, ReportSchema
from harvester.schemas.results import HarvestResultSchema

from api.models import Article, Blog, NewsSite, Report
from importer.management.commands import _news_items
from importer.management.commands._news_items import fetch_news

# Like SpaceDaily's feed: whole sentences as titles, and URLs built from them.
LONG_TITLE = "A" * 283
LONG_URL = "https://spacedaily.com/" + "b" * 200 + "/"


class FakeSource:
    def __init__(self, articles: list[ArticleSchema], **others: Any) -> None:
        self.articles = articles
        self.others = others

    def harvest(self) -> HarvestResultSchema:
        return HarvestResultSchema(articles=self.articles, **self.others)


@pytest.fixture
def news_site() -> Iterator[NewsSite]:
    # The importer caches news sites per process; the database is rolled back after each test.
    _news_items._get_news_site.cache_clear()
    yield NewsSite.objects.create(name="SpaceDaily")
    _news_items._get_news_site.cache_clear()


def _article[S: (ArticleSchema, BlogSchema, ReportSchema)](
    news_site: NewsSite, title: str, url: str, schema: type[S] = ArticleSchema
) -> S:
    return schema(
        title=title,
        summary="A summary.",
        url=url,  # type: ignore[arg-type]
        news_site_id=news_site.pk,
        published_at=datetime(2026, 10, 27, 10, tzinfo=UTC),
        author="Space Daily Editorial Team",
        image_url="https://spacedaily.com/image.jpg",  # type: ignore[arg-type]
    )


@pytest.mark.django_db
class TestFetchNews:
    def test_long_titles_and_urls_are_imported(self, news_site: NewsSite, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(_news_items, "sources", [FakeSource([_article(news_site, LONG_TITLE, LONG_URL)])])

        fetch_news()

        article = Article.objects.get()
        assert article.title == LONG_TITLE
        assert article.url == LONG_URL

    def test_each_kind_is_stored_in_its_own_table(self, news_site: NewsSite, monkeypatch: pytest.MonkeyPatch) -> None:
        source = FakeSource(
            [_article(news_site, "Article", "https://spacedaily.com/article/")],
            blogs=[_article(news_site, "Blog", "https://spacedaily.com/blog/", BlogSchema)],
            reports=[_article(news_site, "Report", "https://spacedaily.com/report/", ReportSchema)],
        )
        monkeypatch.setattr(_news_items, "sources", [source])

        fetch_news()

        assert list(Article.objects.values_list("title", flat=True)) == ["Article"]
        assert list(Blog.objects.values_list("title", flat=True)) == ["Blog"]
        assert list(Report.objects.values_list("title", flat=True)) == ["Report"]
        assert Report.objects.get().authors.get().name == "Space Daily Editorial Team"

    def test_a_failing_item_does_not_stop_the_others(
        self, news_site: NewsSite, monkeypatch: pytest.MonkeyPatch, caplog: Any
    ) -> None:
        too_long = _article(news_site, "B" * 600, "https://spacedaily.com/too-long/")
        articles = [
            _article(news_site, "First", "https://spacedaily.com/first/"),
            too_long,
            _article(news_site, "Last", "https://spacedaily.com/last/"),
        ]
        monkeypatch.setattr(_news_items, "sources", [FakeSource(articles)])

        fetch_news()

        assert set(Article.objects.values_list("title", flat=True)) == {"First", "Last"}
        # Logged as an error, which Sentry reports, with the item that failed.
        errors = [record for record in caplog.records if record.levelname == "ERROR"]
        assert len(errors) == 1
        assert "https://spacedaily.com/too-long/" in errors[0].getMessage()
        # GlitchTip groups logged errors by their message template, so the URL must not be part of it.
        assert errors[0].msg == "Error processing %s from %s"
        assert errors[0].exc_info is not None

    def test_a_failing_first_item_does_not_break_its_author(
        self, news_site: NewsSite, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The author is created for the failing item and rolled back with it; the next item must create it again.
        articles = [
            _article(news_site, "B" * 600, "https://spacedaily.com/too-long/"),
            _article(news_site, "Last", "https://spacedaily.com/last/"),
        ]
        monkeypatch.setattr(_news_items, "sources", [FakeSource(articles)])

        fetch_news()

        article = Article.objects.get()
        assert article.title == "Last"
        assert [author.name for author in article.authors.all()] == ["Space Daily Editorial Team"]

    def test_items_of_a_deleted_news_site_are_skipped(
        self, news_site: NewsSite, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        news_site.delete()
        monkeypatch.setattr(
            _news_items, "sources", [FakeSource([_article(news_site, "New", "https://spacedaily.com/new/")])]
        )

        fetch_news()

        assert not Article.objects.exists()

    def test_a_failing_source_is_logged_by_name(
        self, news_site: NewsSite, monkeypatch: pytest.MonkeyPatch, caplog: Any
    ) -> None:
        class BrokenSource(FakeSource):
            def harvest(self) -> HarvestResultSchema:
                raise ValueError("feed changed")

        monkeypatch.setattr(
            _news_items,
            "sources",
            [BrokenSource([]), FakeSource([_article(news_site, "Other", "https://example.com/other/")])],
        )

        fetch_news()

        assert Article.objects.get().title == "Other"
        errors = [record for record in caplog.records if record.levelname == "ERROR"]
        assert len(errors) == 1
        # A stable template and the source's name, instead of an object repr with a memory address that differs in
        # every cron job and made every run a new issue.
        assert errors[0].msg == "Error harvesting %s"
        assert errors[0].getMessage() == "Error harvesting BrokenSource"
        assert errors[0].exc_info is not None
