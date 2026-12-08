# type: ignore

from django.db.models import Prefetch
from graphene import ObjectType, relay
from graphene_django import DjangoObjectType
from graphene_django.filter import DjangoFilterConnectionField

from api.models import Article, Blog, Event, Launch, NewsSite, Report
from api.models.author import Author
from api.views.filters import BaseFilter, DocsFilter


class ArticleType(DjangoObjectType):
    class Meta:
        model = Article
        exclude = ["is_deleted"]
        filterset_class = DocsFilter
        interfaces = (relay.Node,)

    @classmethod
    def get_queryset(cls, queryset, info):
        return (
            queryset.exclude(is_deleted=True)
            .exclude(news_site__is_deleted=True)
            .order_by("-published_at")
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
        exclude = ["is_deleted"]
        filterset_class = DocsFilter
        interfaces = (relay.Node,)

    @classmethod
    def get_queryset(cls, queryset, info):
        return (
            queryset.exclude(is_deleted=True)
            .exclude(news_site__is_deleted=True)
            .order_by("-published_at")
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
            .order_by("-published_at")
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
    all_articles = DjangoFilterConnectionField(ArticleType)

    blog = relay.Node.Field(BlogType)
    all_blogs = DjangoFilterConnectionField(BlogType)

    report = relay.Node.Field(ReportType)
    all_reports = DjangoFilterConnectionField(ReportType)
