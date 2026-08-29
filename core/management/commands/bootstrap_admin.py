import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create or update a Django superuser from Render environment variables. No-op when ADMIN_PASSWORD is not set."

    def handle(self, *args, **options):
        username = os.getenv("ADMIN_USERNAME", "bcsadmin").strip()
        password = os.getenv("ADMIN_PASSWORD", "")
        email = os.getenv("ADMIN_EMAIL", "rajat@rsen.in").strip()

        if not password:
            self.stdout.write(self.style.WARNING("ADMIN_PASSWORD not set; skipping admin bootstrap."))
            return
        if not username:
            raise SystemExit("ADMIN_USERNAME cannot be empty when ADMIN_PASSWORD is set.")

        User = get_user_model()
        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": email, "is_staff": True, "is_superuser": True},
        )
        user.email = email or user.email
        user.is_staff = True
        user.is_superuser = True
        user.set_password(password)
        user.save(update_fields=["email", "is_staff", "is_superuser", "password"])

        action = "created" if created else "updated"
        self.stdout.write(self.style.SUCCESS(f"Admin user '{username}' {action} successfully."))
