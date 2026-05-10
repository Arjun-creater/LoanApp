from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .serializers import LoanApplicationSerializer
from .models import LoanApplication
from common.permissions import IsAdminUserRole
from .tasks import generate_emi_schedule


class ApplyLoanAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = LoanApplicationSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(
                {
                    "message": "Loan applied successfully"
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
class UpdateLoanStatusAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdminUserRole
    ]

    def patch(self, request, loan_id):

        try:
            loan = LoanApplication.objects.get(id=loan_id)

        except LoanApplication.DoesNotExist:

            return Response(
                {
                    "error": "Loan not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        status_value = request.data.get('status')

        if status_value not in ['APPROVED', 'REJECTED']:

            return Response(
                {
                    "error": "Invalid status"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        loan.status = status_value

        loan.save()
        if status_value == 'APPROVED':
            generate_emi_schedule.delay(loan.id)

        return Response(
            {
                "message": f"Loan {status_value.lower()} successfully"
            }
        )    