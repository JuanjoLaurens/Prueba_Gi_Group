from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from django.db.models import Count
from django.shortcuts import render
from .models import Cliente, Oferta, OrdenContratacion, Candidato
from .serializers import ClienteSerializer, OfertaSerializer, OrdenContratacionSerializer, CandidatoSerializer

# ============================
# CRUD con inhabilitar
# ============================

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.filter(activo=True)
    serializer_class = ClienteSerializer

    @action(detail=True, methods=['patch'])
    def inhabilitar(self, request, pk=None):
        cliente = self.get_object()
        cliente.activo = False
        cliente.save()
        return Response({'status': 'Cliente inhabilitado'})


class OfertaViewSet(viewsets.ModelViewSet):
    queryset = Oferta.objects.filter(activo=True)
    serializer_class = OfertaSerializer

    @action(detail=True, methods=['patch'])
    def inhabilitar(self, request, pk=None):
        oferta = self.get_object()
        oferta.activo = False
        oferta.save()
        return Response({'status': 'Oferta inhabilitada'})


class OrdenContratacionViewSet(viewsets.ModelViewSet):
    queryset = OrdenContratacion.objects.filter(activo=True)
    serializer_class = OrdenContratacionSerializer

    @action(detail=True, methods=['patch'])
    def inhabilitar(self, request, pk=None):
        orden = self.get_object()
        orden.activo = False
        orden.save()
        return Response({'status': 'Orden inhabilitada'})


class CandidatoViewSet(viewsets.ModelViewSet):
    queryset = Candidato.objects.filter(activo=True)
    serializer_class = CandidatoSerializer

    @action(detail=True, methods=['patch'])
    def inhabilitar(self, request, pk=None):
        candidato = self.get_object()
        candidato.activo = False
        candidato.save()
        return Response({'status': 'Candidato inhabilitado'})

    @action(detail=True, methods=['post'])
    def asociar_oferta(self, request, pk=None):
        candidato = self.get_object()
        oferta_id = request.data.get("oferta_id")
        try:
            oferta = Oferta.objects.get(id=oferta_id, activo=True)
            candidato.oferta = oferta
            candidato.save()
            return Response({'status': 'Candidato asociado a oferta'})
        except Oferta.DoesNotExist:
            return Response({'error': 'Oferta no encontrada'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['post'])
    def asociar_orden(self, request, pk=None):
        candidato = self.get_object()
        orden_id = request.data.get("orden_id")
        try:
            orden = OrdenContratacion.objects.get(id=orden_id, activo=True)
            candidato.orden = orden
            candidato.save()
            return Response({'status': 'Candidato asociado a orden'})
        except OrdenContratacion.DoesNotExist:
            return Response({'error': 'Orden no encontrada'}, status=status.HTTP_404_NOT_FOUND)


# ============================
# Reportes
# ============================

@api_view(['GET'])
def ofertas_por_candidato(request):
    candidato_id = request.GET.get('candidato_id')
    if not candidato_id:
        return Response({'error': 'Debe enviar candidato_id'}, status=status.HTTP_400_BAD_REQUEST)
    ofertas = Oferta.objects.filter(candidatos__id=candidato_id, activo=True)
    return Response(OfertaSerializer(ofertas, many=True).data)


@api_view(['GET'])
def ordenes_por_cliente_ciudad(request):
    cliente_id = request.GET.get('cliente_id')
    ciudad = request.GET.get('ciudad')
    if not cliente_id or not ciudad:
        return Response({'error': 'Debe enviar cliente_id y ciudad'}, status=status.HTTP_400_BAD_REQUEST)
    ordenes = OrdenContratacion.objects.filter(cliente_id=cliente_id, ciudad=ciudad, activo=True)
    return Response(OrdenContratacionSerializer(ordenes, many=True).data)


@api_view(['GET'])
def candidatos_examenes_rango(request):
    inicio = request.GET.get('fecha_inicio')
    fin = request.GET.get('fecha_fin')
    if not inicio or not fin:
        return Response({'error': 'Debe enviar fecha_inicio y fecha_fin'}, status=status.HTTP_400_BAD_REQUEST)
    candidatos = Candidato.objects.filter(
        orden__fecha_creacion__range=[inicio, fin],
        orden__examenees__isnull=False,
        activo=True
    ).values('nombre', 'apellido', 'documento')
    return Response(list(candidatos))


@api_view(['GET'])
def ofertas_por_documento(request):
    data = Candidato.objects.filter(activo=True).values('tipo_documento').annotate(total=Count('oferta')).order_by('-total')
    return Response(list(data))


@api_view(['GET'])
def ofertas_por_ciudad_domicilio(request):
    ciudad = request.GET.get('ciudad')
    if not ciudad:
        return Response({'error': 'Debe enviar ciudad'}, status=status.HTTP_400_BAD_REQUEST)
    ofertas = Oferta.objects.filter(candidatos__ciudad_domicilio=ciudad, activo=True)
    return Response(OfertaSerializer(ofertas, many=True).data)


# ============================
# Vistas HTML (Frontend)
# ============================

def vista_clientes(request):
    return render(request, "clientes.html")

def vista_ofertas(request):
    return render(request, "ofertas.html")

def vista_ordenes(request):
    return render(request, "ordenes.html")

def vista_candidatos(request):
    return render(request, "candidatos.html")

def vista_reportes(request):
    return render(request, "reportes.html")
