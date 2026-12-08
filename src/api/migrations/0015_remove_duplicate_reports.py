from django.db import migrations
from django.db.models import Count


def remove_duplicate_reports(apps, schema_editor):  # type: ignore[no-untyped-def]
    """Keeps one report per URL (a visible one if there is, else the oldest) so the unique constraint can be added."""
    report = apps.get_model("api", "Report")
    for url in report.objects.values("url").annotate(n=Count("id")).filter(n__gt=1).values_list("url", flat=True):
        keep = report.objects.filter(url=url).order_by("is_deleted", "id").first()
        report.objects.filter(url=url).exclude(id=keep.id).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("api", "0014_soft_delete_all_models"),
    ]

    operations = [
        migrations.RunPython(remove_duplicate_reports, migrations.RunPython.noop),
    ]
