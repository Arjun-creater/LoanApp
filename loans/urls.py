from django.urls import path
from .views import ApplyLoanAPIView,UpdateLoanStatusAPIView

urlpatterns = [
    path('apply/', ApplyLoanAPIView.as_view()),
    path(
    '<int:loan_id>/status/',
    UpdateLoanStatusAPIView.as_view()
),
]