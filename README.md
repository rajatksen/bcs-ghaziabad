# BCS Ghaziabad - V15

V15 adds a complete annual calendar image panel to the Contact page. The calendar image is database-managed from Django Admin -> Site Settings -> Website Calendar. If no custom image is uploaded, the supplied 2026 calendar image is used automatically.

Run:

```powershell
.venv\Scripts\activate
python manage.py migrate
python manage.py runserver
```

Admin: `http://127.0.0.1:8000/admin/`
Website: `http://127.0.0.1:8000/`

The supplied source PDF is retained separately in the project as `docs/Calander 2026.pdf` where available; the web panel uses a rendered image for predictable responsive display.

## V17 Final UI refinement
- Contact page now has equal-height calendar and contact frames on desktop/laptop, with the supplied “STAY CONNECTED / Be part of the BCS family.” design treatment.
- Complete BCS 2026 calendar fallback is bundled as `core/static/core/img/calendar-2026-full.png` and is shown without cropping using `object-fit: contain`.
- Global viewport-aware spacing reduces unused space and keeps framed sections balanced across desktop, laptop, tablet and mobile widths.
- Upload/replace the annual calendar from Django Admin → Site Settings → Website Calendar.

V29: Published Festival & Event journal items automatically appear in the BCS Calendar; normalized Sharadiya Durgotsav 2026 visibility; hero top crop and stronger responsive header interactions.

## V30.1 homepage correction
V30.1 restores the stable V29 homepage composition. The hero artwork is no longer cropped from the top; it is scaled with `object-fit: contain` inside the existing responsive hero frame so the complete artwork remains visible without increasing the page layout height. No database migration is required for V30.1.
