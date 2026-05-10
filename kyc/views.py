from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .serializers import KYCDocumentSerializer


class UploadKYCDocumentAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = KYCDocumentSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(
                {
                    "message": "Document uploaded successfully"
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )