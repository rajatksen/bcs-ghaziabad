from django.db import migrations, models


def forwards(apps, schema_editor):
    Event = apps.get_model('core', 'Event')
    Post = apps.get_model('core', 'Post')
    existing = set(Post.objects.values_list('title', flat=True))
    for event in Event.objects.all().order_by('display_priority', 'date', 'created_at'):
        title = event.title
        if title in existing:
            # Preserve the event as the authoritative journal/calendar item when a post of
            # the same title already exists, rather than creating a duplicate.
            post = Post.objects.filter(title=title).first()
            if post:
                post.item_type = 'event'
                post.event_date = event.date
                post.event_time = event.time
                post.location = event.location
                post.show_calendar = event.is_published
                post.link_url = event.link_url
                post.is_published = event.is_published
                post.display_priority = event.display_priority
                if event.image and not post.image:
                    post.image = event.image.name
                post.content = event.description or post.content
                post.save()
            continue
        Post.objects.create(
            title=title,
            item_type='event',
            excerpt=(event.description or '')[:280],
            content=event.description or '',
            image=event.image.name if event.image else None,
            published_at=event.created_at,
            event_date=event.date,
            event_time=event.time,
            location=event.location,
            show_calendar=event.is_published,
            link_url=event.link_url,
            is_published=event.is_published,
            featured=event.is_featured,
            display_priority=event.display_priority,
        )
        existing.add(title)

    from datetime import date
    from django.utils import timezone

    starter_events = [
        {
            'title': 'Purnima Pujo',
            'event_date': date(2026, 8, 28),
            'event_time': '06:00 PM onwards',
            'content': 'Purnima Pujo and evening observance for the BCS community. Please check the latest BCS announcement for any timing changes.',
            'display_priority': 1,
        },
        {
            'title': 'Mahalaya',
            'event_date': date(2026, 10, 9),
            'event_time': 'Morning observance',
            'content': 'Mahalaya marks the beginning of the festive season and the ceremonial invocation associated with Sharadiya Durga Puja.',
            'display_priority': 2,
        },
        {
            'title': 'Sharadiya Durgotsav 2026',
            'event_date': date(2026, 10, 16),
            'event_time': 'Various timings',
            'location': 'Vivekanand Shishu Mandir School Ground, F-Block, Kavi Nagar, Ghaziabad (U.P.)',
            'excerpt': 'The 69th Sri Sri Durga Puja 2026 of the Bengalee Cultural Society, Ghaziabad.',
            'content': 'The Bengalee Cultural Society warmly invites devotees, families, friends and well-wishers to Sharadiya Durgotsav 2026. The Society’s supplied programme lists the main celebrations from 16 October 2026 to 21 October 2026 at Vivekanand Shishu Mandir School Ground, F-Block, Kavi Nagar, Ghaziabad. Please refer to the official BCS programme for the detailed itinerary.',
            'display_priority': 3,
        },
    ]
    for data in starter_events:
        title = data['title']
        if not Post.objects.filter(title=title).exists():
            Post.objects.create(
                title=title,
                item_type='event',
                excerpt=data.get('excerpt', data['content'][:280]),
                content=data['content'],
                published_at=timezone.now(),
                event_date=data['event_date'],
                event_time=data['event_time'],
                location=data.get('location', ''),
                show_calendar=True,
                is_published=True,
                featured=True,
                display_priority=data['display_priority'],
            )



def backwards(apps, schema_editor):
    Post = apps.get_model('core', 'Post')
    Post.objects.filter(title='Sharadiya Durgotsav 2026', item_type='event').delete()


class Migration(migrations.Migration):
    dependencies = [('core', '0016_post_event_display_priority')]
    operations = [
        migrations.AddField(model_name='post', name='item_type', field=models.CharField(choices=[('news','Post / News'),('event','Festival & Event')], default='news', max_length=12)),
        migrations.AddField(model_name='post', name='event_date', field=models.DateField(blank=True, help_text='For Festival & Event items, this is the event date.', null=True)),
        migrations.AddField(model_name='post', name='event_time', field=models.CharField(blank=True, help_text='For Festival & Event items, e.g. 6:00 PM onwards.', max_length=80)),
        migrations.AddField(model_name='post', name='location', field=models.CharField(blank=True, help_text='Optional venue/location for an event.', max_length=220)),
        migrations.AddField(model_name='post', name='show_calendar', field=models.BooleanField(default=False, help_text='Show this Festival & Event in the homepage BCS Calendar / Festival & Events panel.')),
        migrations.AddField(model_name='post', name='link_url', field=models.CharField(blank=True, help_text='Optional internal or external destination.', max_length=300)),
        migrations.RunPython(forwards, backwards),
    ]
