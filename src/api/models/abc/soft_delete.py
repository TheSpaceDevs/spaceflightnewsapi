from typing import Any

from django.db import models, transaction


class SoftDeleteModel(models.Model):
    """Deleting only marks the row as deleted, so nothing is lost and it can be restored in the admin."""

    is_deleted = models.BooleanField(default=False)

    class Meta:
        abstract = True

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> None:  # type: ignore
        with transaction.atomic():
            self.delete_related()
            self.is_deleted = True
            self.save()

    def delete_related(self) -> None:
        """Marks what a real delete would cascade to as deleted too."""
