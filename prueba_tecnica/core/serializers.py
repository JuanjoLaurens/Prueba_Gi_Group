from rest_framework import serializers
from .models import Cliente, Oferta, OrdenContratacion, Candidato

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

class OfertaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Oferta
        fields = '__all__'
        
class OrdenContratacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrdenContratacion
        fields = '__all__'

class CandidatoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidato
        fields = '__all__'
