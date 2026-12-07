from rest_framework import serializers
from .models import Complaint

class ComplaintSerializer(serializers.ModelSerializer):

    class Meta:
        model = Complaint

        fields = [
            "id",
            "title",
            "description",
            "category",
            "location",
            "priority",
            "status",
            "created_by",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "priority",
            "status",
            "created_by",
            "created_at",
            "updated_at",
        ]