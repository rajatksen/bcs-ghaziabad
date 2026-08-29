from pathlib import Path

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage
from django.db import models
from django.utils import timezone


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=180, default='Bengalee Cultural Society (Ghaziabad)')
    tagline = models.CharField(max_length=220, default='Preserving Bengalee Art & Culture in Ghaziabad')
    registration = models.CharField(max_length=120, default='Reg no : V965-M, Under Societies Act 1860.')
    email = models.EmailField(default='gzbbcs@gmail.com')
    phone = models.CharField(max_length=40, default='9810750868')
    address = models.CharField(max_length=260, default='Ghaziabad, Uttar Pradesh, India')
    facebook_url = models.URLField(blank=True, default='https://www.facebook.com/')
    instagram_url = models.URLField(blank=True, default='https://www.instagram.com/')
    x_url = models.URLField(blank=True, default='https://x.com/')
    panchang_url = models.URLField(
        blank=True,
        default='https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1271308',
        help_text='Open-source Panchanga reference/source used by the site.',
    )
    panchang_label = models.CharField(max_length=120, default='Open-source North India Panchang')
    payment_qr_image = models.ImageField(upload_to='donations/', blank=True, null=True, help_text='Upload the verified BCS UPI QR scanner image. If left blank, the supplied BCS scanner image is used as the website fallback.')
    calendar_image = models.ImageField(upload_to='calendar/', blank=True, null=True, help_text='Upload the complete BCS annual calendar image shown in the website calendar panel. If blank, the supplied 2026 calendar image is used as the fallback.')
    receipt_signatory = models.CharField(max_length=160, blank=True, default='For Bengali Cultural Society (Ghaziabad)')

    class Meta:
        verbose_name = 'Site settings'
        verbose_name_plural = 'Site settings'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return 'BCS Website Settings'


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact message'
        verbose_name_plural = 'Contact messages'

    def __str__(self):
        return f'{self.name} — {self.subject or "General enquiry"}'


class Event(models.Model):
    title = models.CharField(max_length=160)
    date = models.DateField(null=True, blank=True, help_text='Leave blank when the date is to be announced.')
    time = models.CharField(max_length=80, blank=True)
    location = models.CharField(max_length=220, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    display_priority = models.PositiveIntegerField(default=100, help_text='Lower numbers appear first. Use 1 for the top item, 2 for the next, and so on.')
    link_url = models.CharField(max_length=300, blank=True, help_text='Optional internal or external page opened when visitors click the event.')
    show_in_posts = models.BooleanField(default=False, help_text='Also show this Festival/Event in the homepage Posts / News Updates section.')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['display_priority', 'date', '-created_at']
        verbose_name = 'Event'
        verbose_name_plural = 'Events'

    def __str__(self):
        return self.title

    @property
    def date_label(self):
        return self.date.strftime('%d %b %Y') if self.date else 'DATE TO BE ANNOUNCED'


class Post(models.Model):
    ITEM_TYPES = [('news', 'Post / News'), ('event', 'Festival & Event')]
    title = models.CharField(max_length=180)
    item_type = models.CharField(max_length=12, choices=ITEM_TYPES, default='news')
    excerpt = models.CharField(max_length=280, blank=True)
    content = models.TextField()
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    published_at = models.DateTimeField(default=timezone.now)
    event_date = models.DateField(null=True, blank=True, help_text='For Festival & Event items, this is the event date.')
    event_time = models.CharField(max_length=80, blank=True, help_text='For Festival & Event items, e.g. 6:00 PM onwards.')
    location = models.CharField(max_length=220, blank=True, help_text='Optional venue/location for an event.')
    show_calendar = models.BooleanField(default=False, help_text='Show this Festival & Event in the homepage BCS Calendar / Festival & Events panel.')
    link_url = models.CharField(max_length=300, blank=True, help_text='Optional internal or external destination.')
    is_published = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    display_priority = models.PositiveIntegerField(default=100, help_text='Lower numbers appear first. Use 1 for the top item, 2 for the next, and so on.')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['display_priority', '-featured', '-published_at', '-created_at']
        verbose_name = 'Journal item'
        verbose_name_plural = 'Journal posts & events'

    def __str__(self):
        return self.title

    @property
    def is_event(self):
        return self.item_type == 'event'

    @property
    def event_date_label(self):
        if self.event_date:
            return self.event_date.strftime('%d %b %Y')
        return 'Date to be announced'

    @property
    def display_date(self):
        return self.event_date or self.published_at.date()


private_pdf_storage = FileSystemStorage(location=settings.PRIVATE_MEDIA_ROOT)


class DurgaPujoDocument(models.Model):
    title = models.CharField(max_length=200, default='Durga Pujo Souvenir / Programme')
    pdf_file = models.FileField(upload_to='durga_pujo/pdfs/', storage=private_pdf_storage, help_text='Upload the PDF that visitors may download.')
    preview_image = models.ImageField(upload_to='durga_pujo/previews/', blank=True, null=True, editable=False)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'Durga Pujo PDF'
        verbose_name_plural = 'Durga Pujo PDFs'

    def __str__(self):
        return self.title

    def generate_preview(self):
        if not self.pdf_file:
            return
        try:
            import fitz
        except ImportError:
            return
        try:
            self.pdf_file.open('rb')
            data = self.pdf_file.read()
            self.pdf_file.close()
            doc = fitz.open(stream=data, filetype='pdf')
            if not doc.page_count:
                doc.close()
                return
            page = doc.load_page(0)
            pix = page.get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False)
            png = pix.tobytes('png')
            filename = f'durga_preview_{self.pk or "new"}.png'
            self.preview_image.save(filename, ContentFile(png), save=False)
            doc.close()
            super().save(update_fields=['preview_image'])
        except Exception:
            return


class GalleryImage(models.Model):
    title = models.CharField(max_length=180)
    image = models.ImageField(upload_to='gallery/')
    caption = models.CharField(max_length=280, blank=True)
    source_url = models.URLField(blank=True, help_text='Optional source or album URL for this image.')
    sort_order = models.PositiveIntegerField(default=0)
    is_favourite = models.BooleanField(default=False, help_text='Highlight this image in the public gallery.')
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['sort_order', '-created_at']
        verbose_name = 'Gallery image'
        verbose_name_plural = 'Gallery images'

    def __str__(self):
        return self.title


class PDFDownloadRequest(models.Model):
    document = models.ForeignKey(DurgaPujoDocument, on_delete=models.CASCADE, related_name='download_requests')
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    requested_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-requested_at']
        verbose_name = 'PDF download lead'
        verbose_name_plural = 'PDF download leads'

    def __str__(self):
        return f'{self.name} — {self.document.title}'


class Donation(models.Model):
    STATUS_CHOICES = [
        ('initiated', 'Initiated'),
        ('payment_confirmed', 'Payment confirmed by donor'),
        ('received', 'Received / reconciled by BCS'),
        ('cancelled', 'Cancelled'),
    ]
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    utr = models.CharField(max_length=80, blank=True)
    status = models.CharField(max_length=24, choices=STATUS_CHOICES, default='initiated')
    receipt_number = models.CharField(max_length=40, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(blank=True, null=True)
    receipt_emailed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Donation'
        verbose_name_plural = 'Donations'

    def __str__(self):
        return f'{self.receipt_number or "Donation"} - {self.name}'

    def save(self, *args, **kwargs):
        if not self.receipt_number:
            from uuid import uuid4
            self.receipt_number = f'BCS-{timezone.now():%Y%m%d}-{uuid4().hex[:6].upper()}'
        super().save(*args, **kwargs)

class PujaTiming(models.Model):
    SEASON_CHOICES = [
        ('summer', 'Summer Timings (April – October)'),
        ('winter', 'Winter Timings (November – March)'),
    ]
    season = models.CharField(max_length=20, choices=SEASON_CHOICES, unique=True)
    title = models.CharField(max_length=160)
    html_content = models.TextField(help_text='Trusted admin HTML shown on the Kali Mandir page. Use simple tags such as <div>, <b>, <span>, <p>, <table>.')
    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['season']
        verbose_name = 'Puja & Aarti timing'
        verbose_name_plural = 'Puja & Aarti timings'

    def __str__(self):
        return self.title


class ContactOffice(models.Model):
    label = models.CharField(max_length=80)
    value = models.TextField()
    icon = models.CharField(max_length=30, blank=True, default='')
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'id']
        verbose_name = 'Contact detail'
        verbose_name_plural = 'Contact details'

    def __str__(self):
        return self.label

