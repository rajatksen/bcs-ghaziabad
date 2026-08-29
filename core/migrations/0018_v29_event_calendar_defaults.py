from django.db import migrations


def forwards(apps, schema_editor):
    Post = apps.get_model("core", "Post")
    Post.objects.filter(item_type="event", is_published=True).update(show_calendar=True)
    Post.objects.filter(title__iexact="Sharadiya Durgotsav 2026").update(
        item_type="event", is_published=True, show_calendar=True
    )


def backwards(apps, schema_editor):
    # Keep the unified event items; this migration only normalizes calendar visibility.
    pass


class Migration(migrations.Migration):
    dependencies = [("core", "0017_unified_journal_posts_events")]
    operations = [migrations.RunPython(forwards, backwards)]
