from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from core import views as core_views
from core.views import (
    ClienteViewSet, OfertaViewSet, OrdenContratacionViewSet, CandidatoViewSet,
    ofertas_por_candidato, ordenes_por_cliente_ciudad, candidatos_examenes_rango,
    ofertas_por_documento, ofertas_por_ciudad_domicilio
)

# Router para CRUDs de API
router = routers.DefaultRouter()
router.register(r'clientes', ClienteViewSet)
router.register(r'ofertas', OfertaViewSet)
router.register(r'ordenes', OrdenContratacionViewSet)
router.register(r'candidatos', CandidatoViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),

    # ============================
    # Frontend HTML
    # ============================
    path('', core_views.vista_clientes, name="home"),
    path('clientes/', core_views.vista_clientes, name="clientes"),
    path('ofertas/', core_views.vista_ofertas, name="ofertas"),
    path('ordenes/', core_views.vista_ordenes, name="ordenes"),
    path('candidatos/', core_views.vista_candidatos, name="candidatos"),
    path('reportes/', core_views.vista_reportes, name="reportes"),

    # ============================
    # API CRUD
    # ============================
    path('api/', include(router.urls)),

    # ============================
    # Endpoints de reportes
    # ============================
    path('api/reportes/ofertas-por-candidato/', ofertas_por_candidato),
    path('api/reportes/ordenes-por-cliente-ciudad/', ordenes_por_cliente_ciudad),
    path('api/reportes/candidatos-examenes-rango/', candidatos_examenes_rango),
    path('api/reportes/ofertas-por-documento/', ofertas_por_documento),
    path('api/reportes/ofertas-por-ciudad-domicilio/', ofertas_por_ciudad_domicilio),
]
