from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("core", "0013_sitesettings_panchang_defaults")]

    operations = [
        migrations.AddField(
            model_name="sitesettings",
            name="calendar_image",
            field=models.ImageField(
                upload_to="calendar/",
                blank=True,
                null=True,
                help_text="Upload the complete BCS annual calendar image shown in the website calendar panel. If blank, the supplied 2026 calendar image is used as the fallback.",
            ),
        ),
    ]
