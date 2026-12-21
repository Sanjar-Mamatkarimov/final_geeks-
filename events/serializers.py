from django.db import IntegrityError, transaction
from rest_framework import serializers
from .models import Booking, Event


class EventSerializer(serializers.ModelSerializer):
    available_spots = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = ["id", "title", "description", "date", "location", "max_participants", "available_spots"]

    def validate_max_participants(self, value):
        if value < 1:
            raise serializers.ValidationError("Минимум 1 участник.")
        return value

    def get_available_spots(self, obj):
        return max(0, obj.max_participants - obj.bookings.count())


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["id", "event", "full_name", "email", "created_at"]
        read_only_fields = ["created_at"]

    def create(self, validated_data):
        event = validated_data["event"]
        email = validated_data["email"].strip().lower()
        validated_data["email"] = email

        with transaction.atomic():
            locked_event = Event.objects.select_for_update().get(pk=event.pk)
            if Booking.objects.filter(event=locked_event, email__iexact=email).exists():
                raise serializers.ValidationError({"email": "Дубликат бронирования."})
            if locked_event.bookings.count() >= locked_event.max_participants:
                raise serializers.ValidationError({"non_field_errors": ["Мест нет."]})
            try:
                return Booking.objects.create(**validated_data)
            except IntegrityError:
                raise serializers.ValidationError({"email": "Дубликат бронирования."})