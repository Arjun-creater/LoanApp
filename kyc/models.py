from django.db import models
from django.conf import settings


class KYCDocument(models.Model):

    DOCUMENT_TYPES = (
        ('AADHAR', 'Aadhar'),
        ('PAN', 'PAN'),
        ('SALARY_SLIP', 'Salary Slip'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='kyc_documents'
    )

    document_type = models.CharField(
        max_length=30,
        choices=DOCUMENT_TYPES
    )

    file = models.FileField(upload_to='kyc_documents/')

    is_verified = models.BooleanField(default=False)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.document_type}"