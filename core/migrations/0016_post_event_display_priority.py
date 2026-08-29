from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0015_cleanup_purnima_duplicates'),
    ]

    operations = [
        migrations.AddField(
            model_name='event',
            name='display_priority',
            field=models.PositiveIntegerField(default=100, help_text='Lower numbers appear first. Use 1 for the top item, 2 for the next, and so on.'),
        ),
        migrations.AddField(
            model_name='post',
            name='display_priority',
            field=models.PositiveIntegerField(default=100, help_text='Lower numbers appear first. Use 1 for the top item, 2 for the next, and so on.'),
        ),
    ]
