from rest_framework import serializers
from .models import Author, Genre, Book
import datetime

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

    def validate_publication_year(self, value):
        """
        Validate that the publication year is not in the future.
        """
        if value > datetime.date.today().year:
            raise serializers.ValidationError("Publication year cannot be in the future.")
        return value

    def validate(self, data):
        """
        Validate that if description contains "культы", 
        price cannot be greater than 500.
        """
        description = data.get('description')
        price = data.get('price')
        if 'культы' in description and price > 500:
            raise serializers.ValidationError("Price cannot be greater than 500 if description contains 'культы'.")
        return data

