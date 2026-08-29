from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [('core','0005_seed_bcs_content')]
    operations = [
        migrations.CreateModel(
            name='GalleryImage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=180)),
                ('image', models.ImageField(upload_to='gallery/')),
                ('caption', models.CharField(blank=True, max_length=280)),
                ('sort_order', models.PositiveIntegerField(default=0)),
                ('is_published', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering':['sort_order','-created_at'],'verbose_name':'Gallery image','verbose_name_plural':'Gallery images'},
        )
    ]
