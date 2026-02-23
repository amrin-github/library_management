from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, filters

from new_app.models import Book
from new_app.pagination import BookPagination
from new_app.serializers import BookSerializer


# Create your views here.
class BookViewSet(viewsets.ModelViewSet):

    queryset = Book.objects.all()
    serializer_class = BookSerializer
    pagination_class = BookPagination
    filter_backends = [DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    filterset_fields = ['category','is_available']
    search_fields = ['title', 'author']
    ordering_fields = ['published_date']
    ordering = ['published_date']