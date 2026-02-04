from rest_framework import viewsets
from .serializers import AutorSerializer, EditoraSerializer
from .models import Autor, Editora


class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer


class EditoraViewSet(viewsets.ModelViewSet):
    queryset = Editora.objects.all()
    serializer_class = EditoraSerializer

"""
    Endpoints CRUD completo de Autor:
    - GET /api/autores/ - Lista todos os autores
    - POST /api/autores/ - Cria um novo autor
    - GET /api/autores/{id}/ - Retorna um autor específico
    - PUT /api/autores/{id}/ - Atualiza um autor
    - PATCH /api/autores/{id}/ - Atualiza parcialmente um autor
    - DELETE /api/autores/{id}/ - Deleta um autor

    Endpoints para CRUD completo de Editora:
    - GET /api/editoras/ - Lista todas as editoras
    - POST /api/editoras/ - Cria uma nova editora
    - GET /api/editoras/{id}/ - Retorna uma editora específica
    - PUT /api/editoras/{id}/ - Atualiza uma editora
    - PATCH /api/editoras/{id}/ - Atualiza parcialmente uma editora
    - DELETE /api/editoras/{id}/ - Deleta uma editora
    """