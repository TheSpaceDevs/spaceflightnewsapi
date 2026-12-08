from django.db import migrations, models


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
