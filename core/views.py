from datetime import datetime
from io import BytesIO
from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import ContactMessage, ContactOffice, Donation, DurgaPujoDocument, GalleryImage, PDFDownloadRequest, Post, PujaTiming, SiteSettings


def site_settings():
    return SiteSettings.objects.first() or SiteSettings(
        site_name='Bengalee Cultural Society (Ghaziabad)',
        tagline='Preserving Bengalee Art & Culture in Ghaziabad',
        registration='Reg no : V965-M, Under Societies Act 1860.',
        email='gzbbcs@gmail.com',
        phone='9810750868',
        address='Ghaziabad, Uttar Pradesh, India',
    )


def panchang_for_today():
    try:
        import swisseph as swe
    except ImportError:
        return {'available': False}
    today = timezone.localdate()
    lat, lon, tz = 28.6692, 77.4538, 5.5
    tithi_names = ['Pratipada','Dvitiya','Tritiya','Chaturthi','Panchami','Shashthi','Saptami','Ashtami','Navami','Dashami','Ekadashi','Dwadashi','Trayodashi','Chaturdashi','Purnima']
    nakshatra_names = ['Ashwini','Bharani','Krittika','Rohini','Mrigashirsha','Ardra','Punarvasu','Pushya','Ashlesha','Magha','Purva Phalguni','Uttara Phalguni','Hasta','Chitra','Swati','Vishakha','Anuradha','Jyeshtha','Mula','Purva Ashadha','Uttara Ashadha','Shravana','Dhanishtha','Shatabhisha','Purva Bhadrapada','Uttara Bhadrapada','Revati']
    yoga_names = ['Vishkumbha','Priti','Ayushman','Saubhagya','Shobhana','Atiganda','Sukarma','Dhriti','Shoola','Ganda','Vriddhi','Dhruva','Vyaghata','Harshana','Vajra','Siddhi','Vyatipata','Variyana','Parigha','Shiva','Siddha','Sadhya','Shubha','Shukla','Brahma','Indra','Vaidhriti']
    dt = datetime(today.year, today.month, today.day, 0, 0, 0)
    jd0 = swe.julday(dt.year, dt.month, dt.day, -tz)

    def local_time(jd):
        _, _, _, ut_hours = swe.revjul(jd)
        hours = (ut_hours + tz) % 24
        hh = int(hours)
        mm = int(round((hours - hh) * 60))
        if mm == 60:
            hh, mm = (hh + 1) % 24, 0
        return f'{hh:02d}:{mm:02d}'

    try:
        rise = swe.rise_trans(jd0 - 0.5, swe.SUN, swe.CALC_RISE | swe.BIT_DISC_CENTER, (lon, lat, 0))[1][0]
        setting = swe.rise_trans(jd0 - 0.5, swe.SUN, swe.CALC_SET | swe.BIT_DISC_CENTER, (lon, lat, 0))[1][0]
        sunrise, sunset = local_time(rise), local_time(setting)
    except Exception:
        sunrise = sunset = '—'
        rise = jd0
        setting = jd0 + .5

    try:
        sun, moon = swe.calc_ut(rise, swe.SUN)[0][0], swe.calc_ut(rise, swe.MOON)[0][0]
        elong = (moon - sun) % 360.0
        tithi_slot = int(elong // 12) + 1
        paksha = 'Shukla' if tithi_slot <= 15 else 'Krishna'
        tithi_name = tithi_names[tithi_slot - 1] if tithi_slot <= 15 else ('Amavasya' if tithi_slot == 30 else tithi_names[tithi_slot - 16])
        nak_no = int((moon % 360) // (360/27))
        yoga_no = int(((sun + moon) % 360) // (360/27))
    except Exception:
        paksha, tithi_name, nak_no, yoga_no = '', '—', 0, 0

    kara_index = int(((moon - sun) % 360) // 6)
    if kara_index == 0:
        karana = 'Kimstughna'
    elif kara_index >= 57:
        karana = ['Shakuni','Chatushpada','Naga'][min(kara_index-57,2)]
    else:
        karana = ['Bava','Balava','Kaulava','Taitila','Garaja','Vanija','Vishti'][(kara_index-1) % 7]

    vrat = 'No major tithi-vrat identified today'
    if tithi_name == 'Ekadashi': vrat = 'Ekadashi Vrat'
    elif tithi_name == 'Purnima': vrat = 'Purnima Vrat / Purnima observance'
    elif tithi_name == 'Amavasya': vrat = 'Amavasya observance'

    try:
        rise_seconds = (rise - int(rise)) * 86400
        set_seconds = (setting - int(setting)) * 86400
        noon_seconds = (rise_seconds + set_seconds) / 2
        noon_jd = int(rise) + noon_seconds / 86400
        abhijit_start = noon_jd - (set_seconds-rise_seconds) / 86400 / 30
        abhijit_end = noon_jd + (set_seconds-rise_seconds) / 86400 / 30
        shubh = f'Abhijit Muhurat: {local_time(abhijit_start)} – {local_time(abhijit_end)}'
    except Exception:
        shubh = 'Abhijit Muhurat: refer to detailed Panchang'

    return {'available': True, 'date': today, 'refreshed_date': today, 'tithi': f'{paksha} {tithi_name}', 'nakshatra': nakshatra_names[nak_no], 'yoga': yoga_names[yoga_no], 'karana': karana, 'sunrise': sunrise, 'sunset': sunset, 'vrat': vrat, 'shubh_muhurat': shubh}


def render_page(request, template, **extra):
    settings_obj = site_settings()
    context = {'site': settings_obj, 'lang': request.session.get('site_lang', 'en'), 'panchang': panchang_for_today(), **extra}
    return render(request, f'core/{template}', context)


def set_language(request):
    lang = request.POST.get('language') or request.GET.get('language') or 'en'
    if lang not in {'en', 'bn', 'hi'}:
        lang = 'en'
    request.session['site_lang'] = lang
    request.session.modified = True
    return redirect(request.META.get('HTTP_REFERER', '/'))


def home(request):
    today = timezone.localdate()
    # All published Festival & Event items are part of the BCS Calendar.
    # This removes the previous ambiguity caused by an optional checkbox in Admin.
    events_qs = Post.objects.filter(is_published=True, item_type='event')
    future = list(events_qs.filter(event_date__gte=today).order_by('display_priority', 'event_date', 'created_at')[:3])
    if len(future) < 3:
        existing_ids = [e.pk for e in future]
        extra = events_qs.exclude(pk__in=existing_ids).order_by('display_priority', 'event_date', 'created_at')[:3-len(future)]
        future.extend(list(extra))
    journal_items = list(Post.objects.filter(is_published=True).order_by('display_priority', '-featured', '-published_at', '-created_at'))
    return render_page(request, 'home.html', page_title='Bengalee Cultural Society (Ghaziabad)', events=future, journal_items=journal_items[:6])


def about(request): return render_page(request, 'about.html', page_title='About Us')
def kali_mandir(request):
    timings = PujaTiming.objects.filter(is_published=True).order_by('season')
    return render_page(request, 'kali.html', page_title='Kali Mandir', puja_timings=timings)

def durga_puja(request):
    documents = list(DurgaPujoDocument.objects.filter(is_active=True).order_by('-uploaded_at'))
    selected_id = request.GET.get('document')
    document = next((d for d in documents if str(d.pk) == str(selected_id)), documents[0] if documents else None)
    document_index = documents.index(document) if document in documents else 0
    prev_document = documents[document_index - 1] if documents and document_index > 0 else None
    next_document = documents[document_index + 1] if documents and document_index < len(documents) - 1 else None
    return render_page(request, 'durga.html', page_title='Durga Pujo', document=document, documents=documents, document_index=document_index, prev_document=prev_document, next_document=next_document)


def journal(request):
    items = list(Post.objects.filter(is_published=True).order_by('display_priority', '-featured', '-published_at', '-created_at'))
    focus_id = request.GET.get('item') or request.GET.get('event') or request.GET.get('post')
    selected_item = next((item for item in items if str(item.pk) == str(focus_id)), None)
    return render_page(request, 'journal.html', page_title='BCS Journal', journal_items=items, selected_item=selected_item)


def download_durga_pdf(request):
    document = get_object_or_404(DurgaPujoDocument, pk=request.POST.get('document_id'), is_active=True)
    name, email, phone = request.POST.get('name', '').strip(), request.POST.get('email', '').strip(), request.POST.get('phone', '').strip()
    if not name or not email or not phone:
        messages.error(request, 'Please enter your name, mobile number and email to continue.')
        return redirect('core:durga')
    PDFDownloadRequest.objects.create(document=document, name=name, email=email, phone=phone)
    try:
        return FileResponse(document.pdf_file.open('rb'), as_attachment=True, filename=Path(document.pdf_file.name).name)
    except Exception as exc:
        raise Http404('The requested PDF is temporarily unavailable.') from exc


def _receipt_pdf(donation):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.units import mm

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=18*mm, bottomMargin=18*mm)
    styles = getSampleStyleSheet()
    title = ParagraphStyle('title', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=19, textColor=colors.HexColor('#5a0810'), alignment=TA_CENTER, spaceAfter=8)
    sub = ParagraphStyle('sub', parent=styles['Normal'], fontSize=9.5, leading=13, textColor=colors.HexColor('#6b6057'), alignment=TA_CENTER)
    body = ParagraphStyle('body', parent=styles['Normal'], fontSize=10.5, leading=15)
    small = ParagraphStyle('small', parent=styles['Normal'], fontSize=8.5, leading=12, textColor=colors.HexColor('#6b6057'))
    story = [Paragraph('DONATION ACKNOWLEDGEMENT', title), Paragraph('Bengalee Cultural Society (Ghaziabad)', sub), Paragraph('Reg no : V965-M, Under Societies Act 1860.', sub), Spacer(1, 12)]
    data = [
        ['Receipt No.', donation.receipt_number], ['Donor Name', donation.name], ['Mobile', donation.phone], ['Email', donation.email], ['Donation Amount', f'INR {donation.amount:,.2f}'], ['Payment Reference', donation.utr or 'Submitted by donor'], ['Date', timezone.localdate().strftime('%d %B %Y')],
    ]
    table = Table(data, colWidths=[44*mm, 115*mm])
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(0,-1),colors.HexColor('#f3eadc')),('TEXTCOLOR',(0,0),(0,-1),colors.HexColor('#5a0810')),('FONTNAME',(0,0),(0,-1),'Helvetica-Bold'),('FONTNAME',(1,0),(1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),9.5),('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#dfcfb2')),('VALIGN',(0,0),(-1,-1),'TOP'),('PADDING',(0,0),(-1,-1),7)]))
    story += [table, Spacer(1, 14), Paragraph('<b>With gratitude</b>', body), Paragraph('We gratefully acknowledge the generous support of the donor named above. Your contribution helps the Bengali Cultural Society sustain its spiritual, cultural, community and heritage activities in Ghaziabad and helps carry these traditions forward for future generations.', body), Spacer(1, 12), Paragraph('This document is a donation acknowledgement. It is not a tax-exemption certificate or an 80G certificate unless separately issued by the Society under applicable law.', small), Spacer(1, 18), Paragraph(site_settings().receipt_signatory or 'For Bengali Cultural Society (Ghaziabad)', small)]
    doc.build(story)
    buffer.seek(0)
    return buffer


def donate(request):
    contact_details = ContactOffice.objects.filter(is_published=True)
    return render_page(request, 'donate.html', page_title='Donate', contact_details=contact_details)


def donation_payment(request, donation_id):
    donation = get_object_or_404(Donation, pk=donation_id)
    return render_page(request, 'donation_payment.html', page_title='Donation Payment', donation=donation)


def donation_start(request):
    if request.method != 'POST':
        return redirect('core:donate')
    name = request.POST.get('name','').strip(); email=request.POST.get('email','').strip(); phone=request.POST.get('phone','').strip(); amount=request.POST.get('amount','').strip()
    try:
        from decimal import Decimal
        amount_value = Decimal(amount)
        if amount_value <= 0: raise ValueError
    except Exception:
        messages.error(request, 'Please enter a valid donation amount.')
        return redirect('core:donate')
    if not name or not email or not phone:
        messages.error(request, 'Please complete your name, phone number and email address.')
        return redirect('core:donate')
    donation = Donation.objects.create(name=name, email=email, phone=phone, amount=amount_value)
    return redirect('core:donation_payment', donation_id=donation.pk)


def donation_complete(request, donation_id):
    donation = get_object_or_404(Donation, pk=donation_id)
    if request.method != 'POST':
        return redirect('core:donation_payment', donation_id=donation.pk)
    donation.utr = request.POST.get('utr','').strip()
    donation.status = 'payment_confirmed'
    donation.paid_at = timezone.now()
    donation.save(update_fields=['utr','status','paid_at'])
    pdf = _receipt_pdf(donation)
    receipt_bytes = pdf.getvalue()
    email_sent = False
    try:
        subject = f'BCS Donation Acknowledgement - {donation.receipt_number}'
        body = (f'Dear {donation.name},\n\nThank you for supporting the Bengalee Cultural Society (Ghaziabad). '
                f'Please find attached your donation acknowledgement for INR {donation.amount:,.2f}.\n\n'
                f'Receipt No: {donation.receipt_number}\n'
                f'Payment Reference: {donation.utr or "Submitted by donor"}\n\n'
                'With gratitude,\nBengalee Cultural Society (Ghaziabad)')
        msg = EmailMessage(subject=subject, body=body, from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', site_settings().email), to=[donation.email], reply_to=[site_settings().email])
        msg.attach(f'{donation.receipt_number}.pdf', receipt_bytes, 'application/pdf')
        msg.send(fail_silently=False)
        donation.receipt_emailed_at = timezone.now(); donation.save(update_fields=['receipt_emailed_at'])
        email_sent = True
    except Exception:
        email_sent = False
    request.session['donation_complete'] = {'id': donation.pk, 'email_sent': email_sent}
    return render_page(request, 'donation_receipt.html', page_title='Donation Receipt', donation=donation, email_sent=email_sent)


def donation_receipt_pdf(request, donation_id):
    donation = get_object_or_404(Donation, pk=donation_id)
    return FileResponse(_receipt_pdf(donation), as_attachment=True, filename=f'{donation.receipt_number}.pdf')


def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(name=request.POST.get('name','').strip(), email=request.POST.get('email','').strip(), phone=request.POST.get('phone','').strip(), subject=request.POST.get('subject','').strip(), message=request.POST.get('message','').strip())
        messages.success(request, 'Thank you. Your message has been received by BCS.')
        return redirect('core:contact')
    month_defs = [
        ('Baishakh / বৈশাখ', 'core/img/calendar_months/baishakh.jpg', '2026-04-15', '2026-05-15'),
        ('Joishtha / জ্যৈষ্ঠ', 'core/img/calendar_months/joishtha.jpg', '2026-05-16', '2026-06-15'),
        ('Ashar / আষাঢ়', 'core/img/calendar_months/ashar.jpg', '2026-06-16', '2026-07-17'),
        ('Srabon / শ্রাবণ', 'core/img/calendar_months/srabon.jpg', '2026-07-18', '2026-08-18'),
        ('Bhadro / ভাদ্র', 'core/img/calendar_months/bhadro.jpg', '2026-08-19', '2026-09-18'),
        ('Ashwin / আশ্বিন', 'core/img/calendar_months/ashwin.jpg', '2026-09-19', '2026-10-18'),
        ('Kartik / কার্তিক', 'core/img/calendar_months/kartik.jpg', '2026-10-19', '2026-11-17'),
        ('Agrahayan / অগ্রহায়ণ', 'core/img/calendar_months/agrahayan.jpg', '2026-11-18', '2026-12-16'),
        ('Poush / পৌষ', 'core/img/calendar_months/poush.jpg', '2026-12-17', '2027-01-14'),
        ('Magh / মাঘ', 'core/img/calendar_months/magh.jpg', '2027-01-16', '2027-02-13'),
        ('Falgun / ফাল্গুন', 'core/img/calendar_months/falgun.jpg', '2027-02-14', '2027-03-15'),
        ('Chaitra / চৈত্র', 'core/img/calendar_months/chaitra.jpg', '2027-03-16', '2027-04-14'),
    ]
    today = timezone.localdate()
    calendar_months = [
        {'label': label, 'image': image, 'start': start, 'end': end}
        for label, image, start, end in month_defs
    ]
    current_index = next((i for i, month in enumerate(calendar_months) if month['start'] <= today.isoformat() <= month['end']), 0)
    return render_page(request, 'contact.html', page_title='Contact Us', calendar_months=calendar_months, calendar_current_index=current_index)


def gallery_page(request):
    gallery = GalleryImage.objects.filter(is_published=True).order_by('-is_favourite', 'sort_order', '-created_at')
    return render_page(request, 'gallery.html', page_title='BCS Gallery', gallery=gallery)


def gallery_image(request, pk):
    image = get_object_or_404(GalleryImage, pk=pk, is_published=True)
    try:
        import mimetypes
        content_type = mimetypes.guess_type(image.image.name)[0] or 'application/octet-stream'
        response = FileResponse(image.image.open('rb'), content_type=content_type)
        response['Content-Disposition'] = 'inline'
        response['Cache-Control'] = 'public, max-age=86400'
        response['X-Content-Type-Options'] = 'nosniff'
        return response
    except Exception as exc:
        raise Http404('The requested gallery image is unavailable.') from exc


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk, is_published=True)
    return render_page(request, 'post_detail.html', page_title=post.title, post=post)


def sitemap_xml(request):
    base = request.build_absolute_uri('/')[:-1]
    urls = [base + '/', base + '/about/', base + '/kali-mandir/', base + '/durga-puja/', base + '/journal/', base + '/donate/', base + '/contact/', base + '/gallery/']
    urls.extend(base + f'/posts/{pk}/' for pk in Post.objects.filter(is_published=True).values_list('pk', flat=True))
    body = ''.join(f'<url><loc>{u}</loc></url>' for u in urls)
    return HttpResponse('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + body + '</urlset>', content_type='application/xml')


def robots_txt(request):
    return HttpResponse(f'User-agent: *\nAllow: /\nSitemap: {request.build_absolute_uri("/")}sitemap.xml\n', content_type='text/plain')
