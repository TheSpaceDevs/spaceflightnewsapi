import logging
import time
from functools import lru_cache, partial

from django.db import transaction
from harvester import sources
from harvester.schemas import ArticleSchema, BlogSchema, ReportSchema

from api.models import Article, Author, Blog, NewsSite, Report

logger = logging.getLogger(__name__)


# Not cached: an author created for an item that then fails is rolled back with it, and a cached copy would break
# every later item by that author.
def _get_author(author_name: str) -> Author:
    author_name = author_name.strip()
    author = Author.objects.filter(name=author_name).first()
    if not author:
        logger.info(f"Adding author: {author_name}")
        author = Author.objects.create(name=author_name)

    return author


@lru_cache
def _get_news_site(id: int) -> NewsSite:
    news_site = NewsSite.objects.get(id=id)
    return news_site


def process_item(model: type[Article | Blog | Report], item: ArticleSchema | BlogSchema | ReportSchema) -> None:
    news_site = _get_news_site(id=item.news_site_id)
    author = _get_author(author_name=item.author)

    if model.objects.filter(url=item.url).exists():
        logger.debug(f"{model.__name__} {item.title} already exists")
        return

    logger.info(f"Adding {model.__name__.lower()}: {item.title}")
    new_item = model.objects.create(
        title=item.title,
        url=str(item.url),
        news_site=news_site,
        published_at=item.published_at,
        summary=item.summary,
        image_url=str(item.image_url),
    )
    new_item.authors.add(author)


def fetch_news() -> None:
    logger.info("Fetching news")
    starttime = time.time()
    # Items of a deleted site would otherwise show up again in the API.
    deleted_sites = set(NewsSite.objects.filter(is_deleted=True).values_list("id", flat=True))

    for source in sources:
        # GlitchTip groups logged errors by their message template, so the details go in as arguments. The source's
        # class name instead of the object, whose memory address differs in every cron job and made each run a new
        # issue. `logger.exception` includes the exception and its traceback.
        source_name = type(source).__name__
        try:
            data = source.harvest()
        except Exception:
            logger.exception("Error harvesting %s", source_name)
            continue

        items = [
            (str(item.url), partial(process_item, model, item))
            for model, group in ((Article, data.articles), (Blog, data.blogs), (Report, data.reports))
            for item in group or []
            if item.news_site_id not in deleted_sites
        ]
        for url, process in items:
            # One failing item shouldn't stop the rest of the source. The savepoint undoes a half-saved item (e.g.
            # without its author) and keeps the connection usable after a database error.
            try:
                with transaction.atomic():
                    process()
            except Exception:
                logger.exception("Error processing %s from %s", url, source_name)

    logger.info(f"Finished fetching news in {time.time() - starttime} seconds")
