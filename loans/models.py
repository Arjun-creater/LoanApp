from django.db import models
from django.conf import settings

# Create your models here.
class LoanApplication(models.Model):

    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    EMPLOYMENT_CHOICES = (
        ('SALARIED', 'Salaried'),
        ('SELF_EMPLOYED', 'Self Employed'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='loans'
    )
    loan_amount = models.DecimalField(
    max_digits=12,
    decimal_places=2
)
    interest_rate = models.DecimalField(
         max_digits=5,
        decimal_places=2,
        default=12.00
    )
    tenure_months = models.IntegerField()
    monthly_income = models.DecimalField(
    max_digits=12,
    decimal_places=2
)
    employment_type = models.CharField(
        max_length=30,
        choices=EMPLOYMENT_CHOICES
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.loan_amount}"

class EMISchedule(models.Model):

    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('PAID', 'Paid'),
    )

    loan = models.ForeignKey(
        LoanApplication,
        on_delete=models.CASCADE,
        related_name='emis'
    )

    installment_no = models.IntegerField()

    principal_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    interest_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    due_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Loan {self.loan.id} - EMI {self.installment_no}"