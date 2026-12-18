from rest_framework import serializers
from .models import Session


class SessionSerializer(serializers.ModelSerializer):
    trainer = serializers.StringRelatedField()
    bookings = serializers.StringRelatedField(many=True)

    class Meta:
        model = Session
        fields = ["id", "session_type", "trainer", "start_time", "capacity", "bookings"]