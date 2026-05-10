from celery import shared_task
from datetime import date, timedelta
from decimal import Decimal

from .models import LoanApplication, EMISchedule


@shared_task
def generate_emi_schedule(loan_id):

    try:
        loan = LoanApplication.objects.get(id=loan_id)

    except LoanApplication.DoesNotExist:
        return

    principal = loan.loan_amount
    tenure = loan.tenure_months
    annual_interest = loan.interest_rate

    monthly_interest_rate = (
        annual_interest / Decimal(12 * 100)
    )

    emi = (
        principal *
        monthly_interest_rate *
        ((1 + monthly_interest_rate) ** tenure)
    ) / (
        ((1 + monthly_interest_rate) ** tenure) - 1
    )

    emi = round(emi, 2)

    remaining_principal = principal

    for month in range(1, tenure + 1):

        interest_amount = (
            remaining_principal *
            monthly_interest_rate
        )

        principal_amount = emi - interest_amount

        remaining_principal -= principal_amount

        EMISchedule.objects.create(
            loan=loan,
            installment_no=month,
            principal_amount=round(principal_amount, 2),
            interest_amount=round(interest_amount, 2),
            total_amount=emi,
            due_date=date.today() + timedelta(days=30 * month)
        )

    return "EMI schedule generated successfully"