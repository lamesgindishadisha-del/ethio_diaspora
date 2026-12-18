from django.db import models


class ConciergeRequest(models.Model):
    PILLAR_CHOICES = [
        ('surprise', 'Surprise & Gifting'),
        ('errand', 'Trusted Job & Errand'),
    ]

    CURRENCY_CHOICES = [
        ('USD', 'USD ($)'),
        ('ETB', 'ETB'),
    ]

    STATUS_CHOICES = [
        ('intake', '1. Intake Confirmed'),
        ('sourcing', '2. Sourcing & Pre-Approval'),
        ('proof', '3. Video Proof Sent'),
        ('completed', '4. Completed & Archived'),
    ]

    full_name = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    whatsapp_phone = models.CharField(max_length=40)
    country = models.CharField(max_length=80, blank=True)

    pillar = models.CharField(max_length=20, choices=PILLAR_CHOICES, default='surprise')
    package_name = models.CharField(max_length=120)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='USD')
    estimated_budget = models.CharField(max_length=40, blank=True)

    target_location = models.CharField(max_length=160, default='Addis Ababa')
    details = models.TextField(blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='intake')
    deposit_paid = models.BooleanField(default=False)
    drive_vault_url = models.URLField(blank=True, help_text="Google Drive link for receipts & video proof")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} — {self.package_name} ({self.get_status_display()})"