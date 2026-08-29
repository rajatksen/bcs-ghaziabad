from django.db import migrations
from django.db.models import Q


def cleanup(apps, schema_editor):
    Event = apps.get_model('core', 'Event')
    Post = apps.get_model('core', 'Post')
    purnima_event_q = Q(title__icontains='Purnima Pujo') | Q(title__icontains='Purnima Puja')
    purnima_post_q = Q(title__icontains='Purnima Pujo') | Q(title__icontains='Purnima Puja')
    Event.objects.filter(purnima_event_q).delete()
    Post.objects.filter(purnima_post_q).delete()


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [('core', '0014_sitesettings_calendar_image')]
    operations = [migrations.RunPython(cleanup, noop)]
