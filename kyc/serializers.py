from rest_framework import serializers
from .models import KYCDocument


class KYCDocumentSerializer(serializers.ModelSerializer):

    class Meta:

        model = KYCDocument

        fields = '__all__'

        read_only_fields = [
            'user',
            'is_verified',
        ]