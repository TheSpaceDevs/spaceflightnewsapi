"""Custom admin views for the Spaceflight News API."""

from typing import Any

from django import forms
from django.contrib import admin
from django.contrib.admin.templatetags.admin_urls import admin_urlname
from django.db.models import QuerySet
from django.db.models.functions import Now
from django.http import HttpRequest, HttpResponse
from django.shortcuts import resolve_url
from django.utils.encoding import smart_str
from django.utils.html import format_html, format_html_join
from django.utils.safestring import SafeString

# ignore the type error as it seems there's no package for it
from jet.filters import RelatedFieldAjaxListFilter as JetRelatedFieldAjaxListFilter  # type: ignore

from api.models import Article, Author, Blog, Event, Launch, NewsSite, Provider, Report, Socials
from api.models.abc import NewsItem


class RelatedFieldAjaxListFilter(JetRelatedFieldAjaxListFilter):
    """Jet's related filter, fixed for Django 5, which passes the selected values as a list instead of a single value."""

    def field_choices(self, field: Any, request: HttpRequest, model_admin: admin.ModelAdmin) -> list[tuple[Any, str]]:
        selected = self.lookup_val
        # Let Jet set up its autocomplete widget, but skip its lookup of the selection as that expects a single value.
        self.lookup_val = None
        try:
            super().field_choices(field, request, model_admin)
        finally:
            self.lookup_val = selected

        if selected is None:
            return []

        queryset = field.remote_field.model._default_manager.filter(pk__in=selected)
        return [(item.pk, smart_str(item)) for item in queryset]


class SoftDeleteAdmin(admin.ModelAdmin):
    """Deleting, one or in bulk, only marks rows as deleted: `QuerySet.delete()` would skip the model's `delete()`."""

    list_display = ("__str__", "is_deleted")
    list_filter = ("is_deleted",)

    def delete_queryset(self, request: HttpRequest, queryset: QuerySet) -> None:
        for obj in queryset:
            obj.delete()


class ArticleForm(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={"size": 70}), required=True)


# Register your models here.
# Models that need customization
@admin.register(Article)
@admin.register(Blog)
class ArticleAdmin(admin.ModelAdmin):
    """Admin view for articles and blogs."""

    list_per_page = 30
    form = ArticleForm
    actions = [
        "mark_as_audited",
        "unmark_as_audited",
        "mark_as_deleted",
        "unmark_as_deleted",
    ]
    list_display = (
        "title",
        "thumbnail",
        "published_at_formatted",
        "news_site_formatted",
        "authors_formatted",
        "assigned_launches",
        "assigned_events",
        "featured_formatted",
        "is_deleted_formatted",
        "audited_formatted",
    )
    list_filter = (
        ("launches", RelatedFieldAjaxListFilter),
        ("events", RelatedFieldAjaxListFilter),
        ("authors", RelatedFieldAjaxListFilter),
        "news_site",
        "published_at",
        "featured",
        "is_deleted",
        "audited",
    )
    search_fields = ["title"]
    ordering = ("-published_at",)
    readonly_fields = [
        "image_tag",
    ]
    fields = [
        "title",
        "authors",
        "url",
        "image_url",
        "news_site",
        "summary",
        "published_at",
        "launches",
        "events",
        "image_tag",
        "audited",
        "featured",
        "is_deleted",
    ]

    @admin.action(description="Mark selected articles as audited")
    def mark_as_audited(self, request: HttpRequest, queryset: QuerySet) -> None:
        queryset.update(audited=True)

    @admin.action(description="Unmark selected articles as audited")
    def unmark_as_audited(self, request: HttpRequest, queryset: QuerySet) -> None:
        queryset.update(audited=False)
    
    @admin.action(description="Mark selected articles as deleted")
    def mark_as_deleted(self, request: HttpRequest, queryset: QuerySet) -> None:
        queryset.update(is_deleted=True)

    @admin.action(description="Unmark selected articles as deleted")
    def unmark_as_deleted(self, request: HttpRequest, queryset: QuerySet) -> None:
        queryset.update(is_deleted=False)

    def get_queryset(self, request: HttpRequest) -> QuerySet:
        """Return the queryset with related fields prefetched."""
        qs = super().get_queryset(request).select_related("news_site").prefetch_related("launches", "events", "authors")
        return qs

    @staticmethod
    def thumbnail(obj: NewsItem) -> SafeString:
        """Returns the publication image as an interactive thumbnail."""
        return format_html('<img loading="lazy" src="{}" width=50px class="hover-image-list"/>', obj.image_url)

    @staticmethod
    @admin.display(
        ordering="-published_at",
        description="Published at",
    )
    def published_at_formatted(obj: NewsItem) -> str:
        """Returns the publication datetime as a formatted string."""
        return obj.published_at.strftime("%B %d, %Y – %H:%M")

    @staticmethod
    @admin.display(
        ordering="news_site",
        description="News site",
    )
    def news_site_formatted(obj: NewsItem) -> SafeString:
        """Returns the news site as a hyperlink to the article page."""
        return format_html('<a href="{}">{}</a>', obj.url, obj.news_site)

    @staticmethod
    @admin.display(
        description="Authors",
    )
    def authors_formatted(obj: NewsItem) -> SafeString:
        """Returns the authors as a list of hyperlinks."""
        # format_html escapes the names, which come from external feeds.
        authors_list = [
            format_html(
                '<a href="{}">{}</a>',
                resolve_url(admin_urlname(Author._meta, SafeString("change")), author.id),
                author.name,
            )
            for author in obj.authors.all()
        ]
        # Group into lines of up to 3 authors and join the lines with <br>
        lines = (
            format_html_join(", ", "{}", ((link,) for link in authors_list[i : i + 3]))
            for i in range(0, len(authors_list), 3)
        )
        return format_html_join(SafeString("<br>"), "{}", ((line,) for line in lines))

    @staticmethod
    @admin.display(
        description=format_html(
            '<div  title="{}">{}</div >',
            "LL2 Launches",
            "L",
        ),
    )
    def assigned_launches(obj: NewsItem) -> SafeString:
        """Returns the number of launches assigned to the article."""
        count = obj.launches.count()
        if count == 0:
            return SafeString("")
        return format_html(
            '<div  title="{}" style="text-align:center;background:LawnGreen;color:black">{}</div >',
            "\n".join([launch.name for launch in obj.launches.all()]),
            obj.launches.count(),
        )

    @staticmethod
    @admin.display(
        description=format_html(
            '<div  title="{}">{}</div >',
            "LL2 Events",
            "E",
        )
    )
    def assigned_events(obj: NewsItem) -> SafeString:
        """Returns the number of events assigned to the article."""
        count = obj.events.count()
        if count == 0:
            return SafeString("")
        return format_html(
            '<div  title="{}" style="text-align:center;background:PaleTurquoise;color:black">{}</div >',
            "\n".join([event.name for event in obj.events.all()]),
            obj.events.count(),
        )

    @staticmethod
    @admin.display(
        boolean=True,
        ordering="featured",
        description=format_html(
            '<div  title="{}">{}</div >',
            "Featured",
            "F",
        ),
    )
    def featured_formatted(obj: NewsItem) -> bool:
        """Returns whether the article is featured."""
        return obj.featured

    @staticmethod
    @admin.display(
        boolean=True,
        ordering="is_deleted",
        description=format_html(
            '<div  title="{}">{}</div >',
            "Deleted",
            "D",
        ),
    )
    def is_deleted_formatted(obj: NewsItem) -> bool:
        """Returns whether the article is hidden from the API response."""
        return obj.is_deleted

    @staticmethod
    @admin.display(
        boolean=True,
        ordering="audited",
        description=format_html(
            '<div  title="{}">{}</div >',
            "Audited",
            "A",
        ),
    )
    def audited_formatted(obj: NewsItem) -> bool:
        """Returns whether the article has been audited."""
        return obj.audited

    @staticmethod
    @admin.display(description="Image")
    def image_tag(obj: NewsItem) -> SafeString:
        """Returns the image of the article."""
        return format_html('<img loading="lazy" src="{}" width=50% class="hover-image-detail"/>', obj.image_url)

    def changelist_view(self, request: HttpRequest, extra_context: dict[str, str] | None = None) -> HttpResponse:
        """Customize the title of the article admin view."""
        extra_context = {"title": "News"}
        return super().changelist_view(request, extra_context)

    def save_model(self, request: HttpRequest, obj: NewsItem, form: forms.ModelForm, change: bool) -> None:
        if change:
            # Ignore the type error as obj will be an instance of Article of Blog
            old_object: NewsItem = type(obj).objects.get(pk=obj.pk)  # type: ignore

            # If the audited field is not the same as the old object, update it
            # Otherwise, set it to True by default
            if old_object.audited != obj.audited:
                obj.audited = form.cleaned_data["audited"]
            else:
                obj.audited = True
        else:
            obj.audited = True
        super().save_model(request, obj, form, change)

    def delete_queryset(self, request: HttpRequest, queryset: QuerySet) -> None:
        """Soft delete in bulk too: `QuerySet.delete()` skips the model's `delete()` and removes the rows for good."""
        queryset.update(is_deleted=True, updated_at=Now())


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    """Custom admin view for reports."""

    list_display = ("title", "news_site", "published_at", "is_deleted")
    search_fields = ["title"]
    ordering = ("-published_at",)

    def get_queryset(self, request: HttpRequest) -> QuerySet:
        """Return the queryset with related fields prefetched."""
        return super().get_queryset(request).select_related("news_site")

    def delete_queryset(self, request: HttpRequest, queryset: QuerySet) -> None:
        """Soft delete in bulk too: `QuerySet.delete()` skips the model's `delete()` and removes the rows for good."""
        queryset.update(is_deleted=True, updated_at=Now())


@admin.register(NewsSite)
class NewsSiteAdmin(SoftDeleteAdmin):
    list_display = ("name", "id", "is_deleted")

    def changelist_view(self, request: HttpRequest, extra_context: dict[str, str] | None = None) -> HttpResponse:
        """Customize the title of the news site admin view."""
        extra_context = {"title": "News Sites"}
        return super().changelist_view(request, extra_context)


@admin.register(Event)
class EventAdmin(SoftDeleteAdmin):
    list_display = ("name", "is_deleted")
    search_fields = ["name", "event_id"]


@admin.register(Launch)
class LaunchAdmin(SoftDeleteAdmin):
    list_display = ("name", "is_deleted")
    search_fields = ["name", "launch_id"]


# Models that only need the soft delete
admin.site.register(Provider, SoftDeleteAdmin)
admin.site.register(Author, SoftDeleteAdmin)
admin.site.register(Socials, SoftDeleteAdmin)

# Other customizations
admin.site.site_title = "SNAPI Admin"
admin.site.site_header = "SNAPI Admin"
admin.site.index_title = "Home"
