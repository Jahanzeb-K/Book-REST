from rest_framework import viewsets, filters, permissions
from .models import Book, Category
from .serializers import BookSerializer, CategorySerializer
from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.
# This class handles List, Create, Retrieve, Update, and Delete
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    permission_classes = [permissions.AllowAny]

    filterset_fields = ['author', 'category'] 
    search_fields = ['title']