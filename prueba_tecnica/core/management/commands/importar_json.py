from django.core.management.base import BaseCommand
from core.models import Candidato
import json

class Command(BaseCommand):
    help = 'Importar candidatos desde un json'
    
    def add_arguments(self,parser):
        parser.add_argument('ruta',type=str)
        
    def handle(self, *arg, **kwargs):
        ruta = kwargs['ruta']
        with open(ruta,'r', encoding='utf-8') as f:
            candidatos = json.load(f)
        for C in candidatos:
            Candidato.objects.create(
                nombre=C['nombre'],
                apellido=C['apellido'],
                tipo_documento=C['clasE_DOCTO'],
                documento=C['doctO_IDENT'],
                rh=C['grupO_RH'],
                ciudad_expedicion=C['ciudad_e'],
                ciudad_nacimiento=C['ciudad_n'],
                ciudad_domicilio=C['ciudad_d']
            )
            
            self.stdout.write(self.style.SUCCESS('IMPORTACION COMPLETADA'))
            
    