from django.contrib import admin
from .models import ContactMessage, ContactOffice, Donation, DurgaPujoDocument, GalleryImage, PDFDownloadRequest, Post, PujaTiming, SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Branding', {'fields': ('site_name', 'tagline', 'registration')}),
        ('Contact', {'fields': ('email', 'phone', 'address')}),
        ('Social links', {'fields': ('facebook_url', 'instagram_url', 'x_url')}),
        ('Panchang', {'fields': ('panchang_url', 'panchang_label')}),
        ('Donation / Payment', {'fields': ('payment_qr_image', 'receipt_signatory')}),
        ('Website Calendar', {'fields': ('calendar_image',)}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('display_priority', 'title', 'item_type', 'event_date', 'published_at', 'featured', 'is_published')
    list_filter = ('item_type', 'is_published', 'featured', 'show_calendar', 'event_date', 'published_at')
    search_fields = ('title', 'excerpt', 'content', 'location')
    list_display_links = ('title',)
    list_editable = ('display_priority', 'featured', 'is_published')
    readonly_fields = ('created_at',)
    date_hierarchy = 'published_at'
    ordering = ('display_priority', '-featured', '-published_at', '-created_at')
    save_on_top = True
    fieldsets = (
        ('Journal content', {'fields': ('title', 'item_type', 'excerpt', 'content', 'image')}),
        ('Festival & Event details', {'fields': ('event_date', 'event_time', 'location', 'link_url'), 'description': 'Published Festival & Events automatically appear in BCS Calendar. No separate Event record is required.'}),
        ('Publishing & priority', {'fields': ('display_priority', 'featured', 'is_published', 'published_at')}),
        ('Metadata', {'fields': ('created_at',)}),
    )
    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        return form


@admin.register(DurgaPujoDocument)
class DurgaPujoDocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'is_active')
    list_filter = ('is_active', 'uploaded_at')
    search_fields = ('title', 'description')
    list_editable = ('is_active',)
    readonly_fields = ('preview_image', 'uploaded_at')

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if obj.pdf_file:
            obj.generate_preview()


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_favourite', 'sort_order', 'is_published', 'created_at')
    list_filter = ('is_favourite', 'is_published', 'created_at')
    search_fields = ('title', 'caption', 'source_url')
    list_editable = ('is_favourite', 'sort_order', 'is_published')
    readonly_fields = ('created_at', 'admin_preview')
    save_on_top = True
    fieldsets = ((None, {'fields': ('title', 'image', 'admin_preview', 'caption', 'source_url')}), ('Display', {'fields': ('is_favourite', 'sort_order', 'is_published')}), ('Metadata', {'fields': ('created_at',)}))

    @admin.display(description='Frame preview')
    def admin_preview(self, obj):
        if not obj or not obj.image:
            return 'Upload an image to preview.'
        from django.utils.html import format_html
        return format_html('<div style="width:420px;height:260px;border:1px solid #d8c7a7;border-radius:10px;background:#fffaf1;display:flex;align-items:center;justify-content:center;overflow:hidden"><img src="{}" style="max-width:100%;max-height:100%;object-fit:contain" alt="Preview"></div>', obj.image.url)


@admin.register(PDFDownloadRequest)
class PDFDownloadRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'document', 'requested_at')
    list_filter = ('requested_at', 'document')
    search_fields = ('name', 'email', 'phone')
    readonly_fields = ('requested_at',)



@admin.register(PujaTiming)
class PujaTimingAdmin(admin.ModelAdmin):
    list_display = ('title', 'season', 'is_published', 'updated_at')
    list_filter = ('season', 'is_published')
    list_editable = ('is_published',)
    search_fields = ('title', 'html_content')
    readonly_fields = ('updated_at',)
    fieldsets = (
        (None, {'fields': ('season', 'title', 'html_content')}),
        ('Publishing', {'fields': ('is_published', 'updated_at')}),
    )


@admin.register(ContactOffice)
class ContactOfficeAdmin(admin.ModelAdmin):
    list_display = ('label', 'value', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    search_fields = ('label', 'value')
    fieldsets = ((None, {'fields': ('label', 'value', 'icon')}), ('Display', {'fields': ('sort_order', 'is_published')}))

admin.site.site_header = 'BCS Ghaziabad Administration'
admin.site.site_title = 'BCS Admin'
admin.site.index_title = 'Bengalee Cultural Society — Website CMS'


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('receipt_number', 'name', 'amount', 'status', 'utr', 'created_at', 'receipt_emailed_at')
    list_filter = ('status', 'created_at', 'receipt_emailed_at')
    search_fields = ('receipt_number', 'name', 'email', 'phone', 'utr')
    readonly_fields = ('receipt_number', 'created_at', 'paid_at', 'receipt_emailed_at')
    list_editable = ('status',)
