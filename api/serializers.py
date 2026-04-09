from rest_framework import serializers
from .models import Book, Category


class CategorySerializer(serializers.ModelSerializer):
   # This allows us to see how many books are there in category
   book_count = serializers.IntegerField(source='books.count', read_only=True)

   class Meta:
      model = Category
      fields = ['id', 'name', 'book_count']

class BookSerializer(serializers.ModelSerializer):
   # This shows the category name instead of just ID number
   category_name = serializers.ReadOnlyField(source='category.name')

   class Meta:
      model = Book
      fields = ['id', 'title', 'author', 'published_date', 'isbn', 'category', 'category_name'] 