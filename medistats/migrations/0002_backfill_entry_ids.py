import json
import uuid

from django.db import migrations


def add_ids(apps, schema_editor):
    medistatsData = apps.get_model("medistats", "medistatsData")
    for row in medistatsData.objects.all():
        try:
            data = json.loads(row.data)
        except (ValueError, TypeError):
            continue
        changed = False
        for category in data.values():
            if not isinstance(category, list):
                continue
            for entry in category:
                if isinstance(entry, dict) and "id" not in entry:
                    entry["id"] = uuid.uuid4().hex
                    changed = True
        if changed:
            row.data = json.dumps(data)
            row.save()


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("medistats", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(add_ids, noop),
    ]
