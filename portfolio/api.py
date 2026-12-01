from rest_framework import filters, viewsets, permissions, generics
from .models import Categoria, Tecnologia, Proyecto
from .serializers import CategoriaSerializer, ProyectoSerializer, RegistroSerializer, TecnologiaSerializer, User

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by("nombre")
    serializer_class = CategoriaSerializer

class TecnologiaViewSet(viewsets.ModelViewSet):
    queryset = Tecnologia.objects.order_by("nombre")
    serializer_class = TecnologiaSerializer

class ProyectoViewSet(viewsets.ModelViewSet):
    queryset = Proyecto.objects.order_by("nombre")
    serializer_class = ProyectoSerializer

class RegistroViewSet(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.IsAuthenticated]

class PerfilViewSet(generics.RetrieveAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user