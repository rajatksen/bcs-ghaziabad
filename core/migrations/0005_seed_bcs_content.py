from django.db import migrations


def seed_content(apps, schema_editor):
    SiteSettings = apps.get_model('core', 'SiteSettings')
    Event = apps.get_model('core', 'Event')

    SiteSettings.objects.get_or_create(
        pk=1,
        defaults={
            'site_name': 'Bengalee Cultural Society (Ghaziabad)',
            'tagline': 'Preserving Bengalee Art & Culture in Ghaziabad',
            'registration': 'Reg no : V965-M, Under Societies Act 1860.',
            'email': 'gzbbcs@gmail.com',
            'phone': '9810750868',
            'address': 'Ghaziabad, Uttar Pradesh, India',
            'facebook_url': 'https://www.facebook.com/',
            'instagram_url': 'https://www.instagram.com/',
            'x_url': 'https://x.com/',
            'panchang_url': 'https://panchanga.up.railway.app/',
            'panchang_label': 'Open-source Drik Panchanga ↗',
        },
    )

    for title in ['Purnima Pujo', 'Amavasya Pujo', 'Durga Pujo', 'Lokhi Pujo', 'Kali Pujo']:
        Event.objects.get_or_create(title=title, defaults={'is_published': True, 'is_featured': title == 'Durga Pujo'})


def unseed_content(apps, schema_editor):
    # Keep records created by an administrator; there is intentionally no reverse delete.
    pass


class Migration(migrations.Migration):
    dependencies = [('core', '0004_private_pdf_storage')]
    operations = [migrations.RunPython(seed_content, unseed_content)]
