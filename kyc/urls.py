from django.urls import path
from .views import UploadKYCDocumentAPIView

urlpatterns = [

    path(
        'upload/',
        UploadKYCDocumentAPIView.as_view()
    ),
]