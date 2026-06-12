from django.urls import path
from .views import allocate_seat

urlpatterns = [
    path('allocate/', allocate_seat),
]