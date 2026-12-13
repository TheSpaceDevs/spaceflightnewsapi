# type: ignore

from django.db.models import Prefetch
from graphene import ObjectType, relay
from graphene_django import DjangoObjectType
from graphene_django.filter import DjangoFilterConnectionField
from graphql import GraphQLError
from graphql_relay import get_offset_with_default

from api.models import Article, Blog, Event, Launch, NewsSite, Report
from api.models.author import Author
from api.utils.pagination import CustomLimitOffsetPagination
from api.views.filters import BaseFilter, DocsFilter

MAX_OFFSET = CustomLimitOffsetPagination.max_offset


class LimitedConnectionField(DjangoFilterConnectionField):
    """Caps how deep a page can start, like the REST API's offset; the database reads every row it skips."""

    @classmethod
    def resolve_connection(cls, connection, args, iterable, max_limit=None):
        start = (args.get("offset") or 0) + get_offset_with_default(args.get("after"), -1) + 1
        before = get_offset_with_default(args.get("before"), None)
        # Without `before`, `last` counts back from the very end, the deepest page there is.
        if args.get("last") and before is None:
            raise GraphQLError("`last` needs a `before` cursor. To get older items, filter on `publishedAtLt` instead.")
        if max(start, before or 0) > MAX_OFFSET:
            raise GraphQLError(
                f"A page can start at most {MAX_OFFSET} items in. To go further back, filter on `publishedAtLt` "
                f"with the `publishedAt` of the last result instead."
            )
        return super().resolve_connection(connection, args, iterable, max_limit)


class ArticleType(DjangoObjectType):
    class Meta:
        model = Article
        exclude = ["is_deleted", "audited"]
        filterset_class = DocsFilter
        interfaces = (relay.Node,)

    @classmethod
    def get_queryset(cls, queryset, info):
        return (
            queryset.exclude(is_deleted=True)
            .exclude(news_site__is_deleted=True)
            .order_by("-published_at", "-id")
            .select_related("news_site")
            .prefetch_related(
                Prefetch("launches", queryset=Launch.objects.filter(is_deleted=False)),
                Prefetch("events", queryset=Event.objects.filter(is_deleted=False)),
                Prefetch("authors", queryset=Author.objects.filter(is_deleted=False).select_related("socials")),
            )
        )


class BlogType(DjangoObjectType):
    class Meta:
        model = Blog
        exclude = ["is_deleted", "audited"]
        filterset_class = DocsFilter
        interfaces = (relay.Node,)

    @classmethod
    def get_queryset(cls, queryset, info):
        return (
            queryset.exclude(is_deleted=True)
            .exclude(news_site__is_deleted=True)
            .order_by("-published_at", "-id")
            .select_related("news_site")
            .prefetch_related(
                Prefetch("launches", queryset=Launch.objects.filter(is_deleted=False)),
                Prefetch("events", queryset=Event.objects.filter(is_deleted=False)),
                Prefetch("authors", queryset=Author.objects.filter(is_deleted=False).select_related("socials")),
            )
        )


class ReportType(DjangoObjectType):
    class Meta:
        model = Report
        exclude = ["is_deleted"]
        filterset_class = BaseFilter
        interfaces = (relay.Node,)

    @classmethod
    def get_queryset(cls, queryset, info):
        return (
            queryset.exclude(is_deleted=True)
            .exclude(news_site__is_deleted=True)
            .order_by("-published_at", "-id")
            .select_related("news_site")
            .prefetch_related(
                Prefetch("authors", queryset=Author.objects.filter(is_deleted=False).select_related("socials")),
            )
        )


class LaunchType(DjangoObjectType):
    class Meta:
        model = Launch
        fields = ["id", "launch_id", "name", "last_updated"]
        interfaces = (relay.Node,)


class EventType(DjangoObjectType):
    class Meta:
        model = Event
        fields = ["id", "event_id", "name", "last_updated"]
        interfaces = (relay.Node,)


class NewsSiteType(DjangoObjectType):
    class Meta:
        model = NewsSite
        fields = ["id", "name"]
        interfaces = (relay.Node,)


class Query(ObjectType):
    article = relay.Node.Field(ArticleType)
    all_articles = LimitedConnectionField(ArticleType)

    blog = relay.Node.Field(BlogType)
    all_blogs = LimitedConnectionField(BlogType)

    report = relay.Node.Field(ReportType)
    all_reports = LimitedConnectionField(ReportType)
