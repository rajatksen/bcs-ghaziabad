from django.db import migrations, models


def seed_content(apps, schema_editor):
    PujaTiming = apps.get_model('core', 'PujaTiming')
    ContactOffice = apps.get_model('core', 'ContactOffice')
    Event = apps.get_model('core', 'Event')

    PujaTiming.objects.get_or_create(
        season='summer',
        defaults={
            'title': '☀️ Summer Timings (April – October)',
            'html_content': '''<div class="timing-row"><span>Mangal Arati</span><b>5:00 AM – 5:30 AM</b></div><div class="timing-row"><span>Daily Puja</span><b>8:00 AM</b></div><div class="timing-row"><span>Bhog &amp; Arati</span><b>11:20 AM – 11:50 AM</b></div><div class="timing-row"><span>Afternoon Break</span><b>12:30 PM – 5:00 PM</b></div><div class="timing-row"><span>Evening Arati</span><b>7:00 PM – 8:00 PM</b></div><div class="timing-row"><span>Temple Closes</span><b>9:30 PM</b></div>''',
            'is_published': True,
        }
    )
    PujaTiming.objects.get_or_create(
        season='winter',
        defaults={
            'title': '❄️ Winter Timings (November – March)',
            'html_content': '''<div class="timing-row"><span>Mangal Arati</span><b>6:00 AM – 6:30 AM</b></div><div class="timing-row"><span>Daily Puja</span><b>8:30 AM</b></div><div class="timing-row"><span>Bhog &amp; Arati</span><b>11:20 AM – 11:50 AM</b></div><div class="timing-row"><span>Afternoon Break</span><b>1:00 PM – 4:30 PM</b></div><div class="timing-row"><span>Evening Arati</span><b>6:00 PM – 7:00 PM</b></div><div class="timing-row"><span>Temple Closes</span><b>9:00 PM</b></div>''',
            'is_published': True,
        }
    )
    defaults = [
        ('Location', 'C-15, Kali Mandir, Kali Mandir Marg, Ashok Nagar, Ghaziabad, Uttar Pradesh – 201001', '⌖', 10),
        ('Phone', '+91 9810750868', '☎', 20),
        ('Email', 'gzbbcs@gmail.com', '✉', 30),
        ('Website', 'www.bcsghaziabad.com', '◉', 40),
        ('Office Hours', 'For enquiries, please contact BCS before visiting for special events or services.', '◷', 50),
    ]
    for label, value, icon, order in defaults:
        ContactOffice.objects.get_or_create(label=label, defaults={'value': value, 'icon': icon, 'sort_order': order, 'is_published': True})
    # Allow existing events to be surfaced in Posts / News Updates by the admin.
    Event.objects.filter(title__in=['Purnima Pujo', 'Mahalaya', 'Durga Puja Itinerary']).update(show_in_posts=True)


def reverse_seed(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [('core', '0011_event_link_url')]
    operations = [
        migrations.AddField(
            model_name='event', name='show_in_posts',
            field=models.BooleanField(default=False, help_text='Also show this Festival/Event in the homepage Posts / News Updates section.'),
        ),
        migrations.CreateModel(
            name='ContactOffice',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('label', models.CharField(max_length=80)),
                ('value', models.TextField()),
                ('icon', models.CharField(blank=True, default='', max_length=30)),
                ('sort_order', models.PositiveIntegerField(default=0)),
                ('is_published', models.BooleanField(default=True)),
            ],
            options={'verbose_name': 'Contact detail', 'verbose_name_plural': 'Contact details', 'ordering': ['sort_order', 'id']},
        ),
        migrations.CreateModel(
            name='PujaTiming',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('season', models.CharField(choices=[('summer', 'Summer Timings (April – October)'), ('winter', 'Winter Timings (November – March)')], max_length=20, unique=True)),
                ('title', models.CharField(max_length=160)),
                ('html_content', models.TextField(help_text='Trusted admin HTML shown on the Kali Mandir page. Use simple tags such as <div>, <b>, <span>, <p>, <table>.')),
                ('is_published', models.BooleanField(default=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={'verbose_name': 'Puja & Aarti timing', 'verbose_name_plural': 'Puja & Aarti timings', 'ordering': ['season']},
        ),
        migrations.RunPython(seed_content, reverse_seed),
    ]
