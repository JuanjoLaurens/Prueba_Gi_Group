from django.db import models

# Modelo de clientes
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)  
    ciudad = models.CharField(max_length=100)  
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
    

# Modelo de Ofertas
class Oferta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    cargo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    ciudad = models.CharField(max_length=100)  
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.cargo} - {self.cliente.nombre}"
    

# Modelo de Contrataciones
class OrdenContratacion(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    cargo = models.CharField(max_length=100)
    examenees = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.cargo} - {self.cliente.nombre}" 


# Modelo de Candidatos
class Candidato(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    tipo_documento = models.CharField(max_length=20)
    documento = models.CharField(max_length=50, unique=True)
    fecha_nacimiento = models.CharField(max_length=20, blank=True, null=True)
    rh = models.CharField(max_length=3, blank=True, null=True)
    ciudad_expedicion = models.CharField(max_length=100, blank=True, null=True)
    ciudad_nacimiento = models.CharField(max_length=100, blank=True, null=True)
    ciudad_domicilio = models.CharField(max_length=100, blank=True, null=True)
    oferta = models.ForeignKey(Oferta, on_delete=models.SET_NULL, blank=True, null=True)
    orden = models.ForeignKey(OrdenContratacion, on_delete=models.SET_NULL, blank=True, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.documento}"
