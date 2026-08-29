from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('core', '0008_donation_payment_event_links')]
    operations = [
        migrations.AddField(
            model_name='galleryimage',
            name='source_url',
            field=models.URLField(blank=True, help_text='Optional source or album URL for this image.'),
        ),
        migrations.AddField(
            model_name='galleryimage',
            name='is_favourite',
            field=models.BooleanField(default=False, help_text='Highlight this image in the public gallery.'),
        ),
    ]
