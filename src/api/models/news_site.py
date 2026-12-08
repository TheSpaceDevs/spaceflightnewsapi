from typing import Any, Literal

from django.db import models, transaction
from django.db.models.functions import Now


class NewsSite(models.Model):
    name = models.CharField(max_length=250, db_index=True)
    is_deleted = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.name

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> None:  # type: ignore
        """Mark the site and its news items as deleted instead of actually deleting them."""
        with transaction.atomic():
            for items in (self.article_set, self.blog_set, self.report_set):  # type: ignore[attr-defined]
                items.update(is_deleted=True, updated_at=Now())
            self.is_deleted = True
            self.save()

    @staticmethod
    def autocomplete_search_fields() -> tuple[Literal["name"],]:
        return ("name",)
