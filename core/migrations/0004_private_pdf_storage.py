from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('core', '0003_site_documents')]
    operations = [
        migrations.AlterField(
            model_name='durgapujodocument',
            name='pdf_file',
            field=models.FileField(
                help_text='Upload the PDF that visitors may download.',
                storage=FileSystemStorage(location=settings.PRIVATE_MEDIA_ROOT),
                upload_to='durga_pujo/pdfs/',
            ),
        ),
    ]
