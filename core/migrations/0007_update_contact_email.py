from django.db import migrations

def update_email(apps, schema_editor):
    SiteSettings = apps.get_model("core", "SiteSettings")
    SiteSettings.objects.filter(email="info@bcsghaziabad.com").update(email="gzbbcs@gmail.com")

class Migration(migrations.Migration):
    dependencies = [("core", "0006_galleryimage")]
    operations = [migrations.RunPython(update_email, migrations.RunPython.noop)]
