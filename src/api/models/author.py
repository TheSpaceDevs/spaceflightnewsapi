from django.db import models

from api.models.abc.soft_delete import SoftDeleteModel
from api.models.socials import Socials


class Author(SoftDeleteModel):
    name = models.CharField(max_length=250, db_index=True)
    socials = models.ForeignKey(Socials, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self) -> str:
        return self.name

    @property
    def visible_socials(self) -> Socials | None:
        """The socials the API shows: none when they were deleted."""
        return None if self.socials is None or self.socials.is_deleted else self.socials
