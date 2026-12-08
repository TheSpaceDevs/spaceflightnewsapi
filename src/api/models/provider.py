from django.db import models

from api.models.abc.soft_delete import SoftDeleteModel


class Provider(SoftDeleteModel):
    name = models.CharField(max_length=250)

    def __str__(self) -> str:
        return self.name

    def delete_related(self) -> None:
        for items in (self.launch_set, self.event_set):  # type: ignore[attr-defined]
            items.update(is_deleted=True)
