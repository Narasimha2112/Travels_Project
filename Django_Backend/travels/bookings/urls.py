from django.urls import path
from .views import *

urlpatterns = [
    path('buses/', BusListCreateView.as_view()),
    path('register/',RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('user/<int:user_id>/bookings/', UserBookingView.as_view()),
    path('booking/', BookingView.as_view()),
]
