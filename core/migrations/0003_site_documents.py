from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.db import migrations, models
import django.utils.timezone


class Migration(migrations.Migration):
    dependencies = [('core', '0002_event_post')]
    operations = [
        migrations.CreateModel(
            name='SiteSettings',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('site_name', models.CharField(default='Bengalee Cultural Society (Ghaziabad)', max_length=180)),
                ('tagline', models.CharField(default='Preserving Bengalee Art & Culture in Ghaziabad', max_length=220)),
                ('registration', models.CharField(default='Reg no : V965-M, Under Societies Act 1860.', max_length=120)),
                ('email', models.EmailField(default='info@bcsghaziabad.com', max_length=254)),
                ('phone', models.CharField(default='9810750868', max_length=40)),
                ('address', models.CharField(default='Ghaziabad, Uttar Pradesh, India', max_length=260)),
                ('facebook_url', models.URLField(blank=True, default='https://www.facebook.com/')),
                ('instagram_url', models.URLField(blank=True, default='https://www.instagram.com/')),
                ('x_url', models.URLField(blank=True, default='https://x.com/')),
                ('panchang_url', models.URLField(blank=True, default='https://panchanga.up.railway.app/')),
                ('panchang_label', models.CharField(default='Open-source Drik Panchanga ↗', max_length=120)),
            ],
            options={'verbose_name': 'Site settings', 'verbose_name_plural': 'Site settings'},
        ),
        migrations.CreateModel(
            name='DurgaPujoDocument',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(default='Durga Pujo Souvenir / Programme', max_length=200)),
                ('pdf_file', models.FileField(help_text='Upload the PDF that visitors may download.', storage=FileSystemStorage(location=settings.PRIVATE_MEDIA_ROOT), upload_to='durga_pujo/pdfs/')),
                ('preview_image', models.ImageField(blank=True, editable=False, null=True, upload_to='durga_pujo/previews/')),
                ('description', models.TextField(blank=True)),
                ('is_active', models.BooleanField(default=True)),
                ('uploaded_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ['-uploaded_at'], 'verbose_name': 'Durga Pujo PDF', 'verbose_name_plural': 'Durga Pujo PDFs'},
        ),
        migrations.CreateModel(
            name='PDFDownloadRequest',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=120)),
                ('email', models.EmailField(max_length=254)),
                ('phone', models.CharField(max_length=30)),
                ('requested_at', models.DateTimeField(auto_now_add=True)),
                ('document', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='download_requests', to='core.durgapujodocument')),
            ],
            options={'ordering': ['-requested_at'], 'verbose_name': 'PDF download lead', 'verbose_name_plural': 'PDF download leads'},
        ),
    ]
