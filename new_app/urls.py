from django.urls import path, include
from rest_framework.routers import DefaultRouter

from new_app import views

router = DefaultRouter()
router.register(r"books", views.BookViewSet, basename="book")

urlpatterns = [
    path("", include(router.urls)),
]