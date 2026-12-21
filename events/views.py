from rest_framework import permissions, viewsets
from .models import Booking, Event
from .serializers import BookingSerializer, EventSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by("date")
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filterset_fields = ["location"]
    search_fields = ["title", "location"]


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.select_related("event").order_by("-created_at")
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["event", "email"]
    search_fields = ["full_name", "email"]