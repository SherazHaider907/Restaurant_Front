from django.urls import path
from core.views import contact, home,reservations, menu, track_order

urlpatterns = [
    path('', home, name='home'),
    path('menu/', menu, name='menu'),
    path('track-order/', track_order, name='track_order'),
    path('reservations/', reservations, name='reservations'),
    path('contact/', contact, name='contact'),

]