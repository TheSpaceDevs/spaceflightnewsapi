from typing import Literal

from django.db import models
from django.db.models.functions import Now

from api.models.abc.soft_delete import SoftDeleteModel


class NewsSite(SoftDeleteModel):
    name = models.CharField(max_length=250, db_index=True)

    def __str__(self) -> str:
        return self.name

    def delete_related(self) -> None:
        for items in (self.article_set, self.blog_set, self.report_set):  # type: ignore[attr-defined]
            items.update(is_deleted=True, updated_at=Now())

    @staticmethod
    def autocomplete_search_fields() -> tuple[Literal["name"],]:
        return ("name",)
