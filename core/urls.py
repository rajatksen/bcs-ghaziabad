from django.urls import path
from . import views

app_name = 'core'
urlpatterns = [
    path('', views.home, name='home'),
    path('language/', views.set_language, name='set_language'),
    path('about/', views.about, name='about'),
    path('kali-mandir/', views.kali_mandir, name='kali'),
    path('durga-puja/', views.durga_puja, name='durga'),
    path('durga-puja/download/', views.download_durga_pdf, name='download_durga_pdf'),
    path('donate/', views.donate, name='donate'),
    path('donate/start/', views.donation_start, name='donation_start'),
    path('donate/payment/<int:donation_id>/', views.donation_payment, name='donation_payment'),
    path('donate/complete/<int:donation_id>/', views.donation_complete, name='donation_complete'),
    path('donate/receipt/<int:donation_id>/', views.donation_receipt_pdf, name='donation_receipt_pdf'),
    path('contact/', views.contact, name='contact'),
    path('gallery/', views.gallery_page, name='gallery'),
    path('gallery/image/<int:pk>/', views.gallery_image, name='gallery_image'),
    path('journal/', views.journal, name='journal'),
    path('posts/<int:pk>/', views.post_detail, name='post_detail'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap'),
    path('robots.txt', views.robots_txt, name='robots'),
]
