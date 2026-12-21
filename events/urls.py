from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import BookingViewSet, EventViewSet

router = DefaultRouter()
router.register("events", EventViewSet)
router.register("bookings", BookingViewSet)

urlpatterns = [path("", include(router.urls))]