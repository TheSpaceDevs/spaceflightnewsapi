from django.db import migrations, models


# Separate from 0015: Postgres can't ALTER a table in the transaction that just deleted rows from it.
class Migration(migrations.Migration):
    dependencies = [
        ("api", "0015_remove_duplicate_reports"),
    ]

    operations = [
        migrations.AlterField(
            model_name="report",
            name="url",
            field=models.URLField(max_length=500, unique=True),
        ),
    ]
