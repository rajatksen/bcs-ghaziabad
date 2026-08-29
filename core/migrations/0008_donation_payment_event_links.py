from django.db import migrations, models
from django.utils import timezone


def seed_upcoming_events(apps, schema_editor):
    Event = apps.get_model('core', 'Event')
    featured_titles = {
        'Purnima Pujo': {
            'date': __import__('datetime').date(2026, 8, 28),
            'time': '6:00 PM onwards',
            'description': 'Shravana Purnima Pujo and evening observance. Date aligned to the North India Purnima calendar.',
        },
        'Mahalaya': {
            'date': __import__('datetime').date(2026, 10, 9),
            'time': 'Morning observance',
            'description': 'Mahalaya marks the auspicious beginning of the Sharadiya Durga Puja season.',
        },
        'Durga Puja 2026': {
            'date': __import__('datetime').date(2026, 10, 16),
            'time': '16 Oct - 21 Oct 2026',
            'description': '69th Sri Sri Durga Puja 2026. Click to view the complete Durga Puja Itinerary and programme.',
            'link_url': '/durga-puja/#puja-itinerary',
        },
    }
    Event.objects.all().update(is_featured=False)
    for title, values in featured_titles.items():
        obj, _ = Event.objects.get_or_create(title=title, defaults={'is_published': True})
        for key, value in values.items():
            setattr(obj, key, value)
        obj.is_published = True
        obj.is_featured = True
        obj.save()


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [('core', '0007_update_contact_email')]
    operations = [
        migrations.AddField(model_name='sitesettings', name='payment_qr_image', field=models.ImageField(blank=True, help_text='Verified donation UPI QR scanner image. Leave blank until verified.', null=True, upload_to='donations/')),
        migrations.AddField(model_name='sitesettings', name='receipt_signatory', field=models.CharField(blank=True, default='For Bengali Cultural Society (Ghaziabad)', max_length=160)),
        migrations.AddField(model_name='event', name='link_url', field=models.CharField(blank=True, help_text='Optional internal or external page opened when visitors click the event.', max_length=300)),
        migrations.CreateModel(
            name='Donation',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=120)),
                ('email', models.EmailField(max_length=254)),
                ('phone', models.CharField(max_length=30)),
                ('amount', models.DecimalField(decimal_places=2, max_digits=12)),
                ('utr', models.CharField(blank=True, max_length=80)),
                ('status', models.CharField(choices=[('initiated', 'Initiated'), ('payment_confirmed', 'Payment confirmed by donor'), ('received', 'Received / reconciled by BCS'), ('cancelled', 'Cancelled')], default='initiated', max_length=24)),
                ('receipt_number', models.CharField(blank=True, max_length=40, unique=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('paid_at', models.DateTimeField(blank=True, null=True)),
                ('receipt_emailed_at', models.DateTimeField(blank=True, null=True)),
            ],
            options={'ordering': ['-created_at'], 'verbose_name': 'Donation', 'verbose_name_plural': 'Donations'},
        ),
        migrations.RunPython(seed_upcoming_events, noop_reverse),
    ]
