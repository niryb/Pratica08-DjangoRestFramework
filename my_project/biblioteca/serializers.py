from rest_framework import serializers
from .models import Autor, Editora

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = ['id', 'nome']

class EditoraSerializer(serializers.ModelSerializer):
     livros = serializers.StringRelatedField(
        many=True,
        read_only=True
     )
     class Meta:
        model = Editora
        fields = ['id', 'nome', 'livros']