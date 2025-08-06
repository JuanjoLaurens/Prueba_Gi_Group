from django.contrib import admin
from .models import Cliente, Oferta, OrdenContratacion, Candidato

# Register your models here.

admin.site.register(Cliente)
admin.site.register(Oferta)
admin.site.register(OrdenContratacion)
admin.site.register(Candidato)