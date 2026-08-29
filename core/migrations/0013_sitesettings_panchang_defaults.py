from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0012_puja_timing_contact_event_news"),
    ]

    operations = [
        migrations.AlterField(
            model_name="sitesettings",
            name="panchang_url",
            field=models.URLField(
                blank=True,
                default="https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1271308",
            ),
        ),
        migrations.AlterField(
            model_name="sitesettings",
            name="panchang_label",
            field=models.CharField(
                default="Open-source North India Panchang",
                max_length=120,
            ),
        ),
        migrations.AlterField(
            model_name="sitesettings",
            name="payment_qr_image",
            field=models.ImageField(
                upload_to="donations/",
                blank=True,
                null=True,
                help_text="Upload the verified BCS UPI QR scanner image. If left blank, the supplied BCS scanner image is used as the website fallback.",
            ),
        ),
    ]
