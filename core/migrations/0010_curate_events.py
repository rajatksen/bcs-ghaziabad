from datetime import date
from django.db import migrations


def curate(apps, schema_editor):
    Event = apps.get_model('core', 'Event')
    SiteSettings = apps.get_model('core', 'SiteSettings')
    settings = SiteSettings.objects.first()
    if settings:
        settings.facebook_url = 'https://www.facebook.com/share/1D279QYNhJ/'
        settings.panchang_url = 'https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1271308'
        settings.panchang_label = 'Drik Panchang — Ghaziabad'
        settings.save(update_fields=['facebook_url', 'panchang_url', 'panchang_label'])

    # Keep only the three requested homepage highlights.
    Event.objects.filter(title__in=['Purnima Pujo', 'Amavasya Pujo', 'Durga Pujo', 'Durga Puja']).update(is_featured=False)
    p, _ = Event.objects.get_or_create(title='Purnima Pujo', defaults={'is_published': True})
    p.date = date(2026, 8, 28)
    p.time = p.time or 'Puja timings to be announced'
    p.is_published = True
    p.is_featured = True
    p.save()

    m, _ = Event.objects.get_or_create(title='Mahalaya', defaults={'is_published': True})
    m.date = date(2026, 10, 10)
    m.time = m.time or 'Mahalaya observance'
    m.description = m.description or 'Mahalaya marks the sacred beginning of the Sharadiya season and the invocation of the Goddess.'
    m.is_published = True
    m.is_featured = True
    m.save()

    d = Event.objects.filter(title__in=['Durga Pujo', 'Durga Puja', 'Durga Puja Itinerary']).order_by('id').first()
    if not d:
        d = Event.objects.create(title='Durga Puja Itinerary', is_published=True)
    d.title = 'Durga Puja Itinerary'
    d.date = date(2026, 10, 16)
    d.time = d.time or '16 Oct – 21 Oct 2026'
    d.description = d.description or 'View the complete 69th Sri Sri Durga Puja 2026 itinerary and programme.'
    d.link_url = '/durga-puja/'
    d.is_published = True
    d.is_featured = True
    d.save()


def uncurate(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [('core', '0009_gallery_favourites')]
    operations = [migrations.RunPython(curate, uncurate)]
