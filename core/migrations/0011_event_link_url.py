from django.db import migrations, models


def repair_event_link_url(apps, schema_editor):
    """
    Repair migration for databases created/upgraded with older BCS V10 builds.

    Migration 0008 already declared Event.link_url. Some existing databases,
    however, have 0008 recorded as applied while the physical SQLite column is
    missing (for example after an older migration file was edited). This
    migration repairs the physical schema without changing Django's migration
    state for the Event model.
    """
    connection = schema_editor.connection
    Event = apps.get_model("core", "Event")
    table = Event._meta.db_table

    with connection.cursor() as cursor:
        columns = {col.name for col in connection.introspection.get_table_description(cursor, table)}

    if "link_url" not in columns:
        field = Event._meta.get_field("link_url")
        schema_editor.add_field(Event, field)


def reverse_repair(apps, schema_editor):
    # Deliberately do nothing. We must not remove a field that belongs to the
    # canonical model state established by migration 0008.
    pass


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0010_curate_events"),
    ]

    operations = [
        migrations.RunPython(repair_event_link_url, reverse_repair),
    ]
