from django.db.models import Prefetch
from django_filters import rest_framework
from rest_framework import viewsets

from api.models import Article
from api.models.author import Author
from api.models.event import Event
from api.models.launch import Launch
from api.serializers import ArticleSerializer
from api.views.filters import DocsFilter, SearchFilter


class ArticleViewSet(viewsets.ReadOnlyModelViewSet):  # type: ignore
    queryset = (
        Article.objects.exclude(is_deleted=True)
        .exclude(news_site__is_deleted=True)
        .prefetch_related(
            Prefetch("launches", queryset=Launch.objects.filter(is_deleted=False).select_related("provider")),
            Prefetch("events", queryset=Event.objects.filter(is_deleted=False).select_related("provider")),
            Prefetch("authors", queryset=Author.objects.filter(is_deleted=False).select_related("socials")),
        )
        .select_related("news_site")
        .order_by("-published_at", "-id")
    )
    serializer_class = ArticleSerializer
    authentication_classes = []
    filter_backends = [
        rest_framework.DjangoFilterBackend,
        SearchFilter,
    ]
    filterset_class = DocsFilter
    search_fields = ["title", "summary", "news_site__name"]
