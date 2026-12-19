from django.db import models

# Create your models here.

class CodigoRetencion(models.Model):
    class Impuesto(models.TextChoices):
        RENTA = "RENTA", "Impuesto a la Renta"
        IVA = "IVA", "IVA"

    codigo = models.CharField(max_length=10)
    descripcion = models.CharField(max_length=255, blank=True)
    impuesto = models.CharField(max_length=5, choices=Impuesto.choices)
    porcentaje = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["impuesto", "codigo"], name="codigo_unico_por_impuesto"),
        ]

    def __str__(self):
        return f"{self.impuesto} {self.codigo} ({self.porcentaje}%)"


class RetencionQuerySet(models.QuerySet):
    def vigentes(self):
        # Las anuladas se conservan, pero no cuentan en totales ni reportes
        return self.exclude(estado=Retencion.Estado.ANULADA)


class Retencion(models.Model):
    class Estado(models.TextChoices):
        AUTORIZADA = "AUT", "Autorizada"
        ANULADA = "ANU", "Anulada"

    class Origen(models.TextChoices):
        PDF = "pdf", "PDF"
        MANUAL = "manual", "Manual"
        CSV = "csv", "CSV"

    clave_acceso = models.CharField(max_length=49, unique=True)
    numero = models.CharField(max_length=17)              # 001-002-123456789
    fecha_emision = models.DateField()
    fecha_autorizacion = models.DateTimeField(null=True, blank=True)
    ejercicio_fiscal = models.CharField(max_length=7)     # MM/AAAA
    emisor_ruc = models.CharField(max_length=13)
    emisor_razon_social = models.CharField(max_length=255)
    sujeto_identificacion = models.CharField(max_length=13)
    sujeto_razon_social = models.CharField(max_length=255)
    pdf_archivo = models.FileField(upload_to="retenciones/%Y/%m/", blank=True)
    origen = models.CharField(max_length=6, choices=Origen.choices, default=Origen.PDF)
    estado = models.CharField(max_length=3, choices=Estado.choices, default=Estado.AUTORIZADA)
    fecha_anulacion = models.DateField(null=True, blank=True)
    notas = models.TextField(blank=True)
    revisada = models.BooleanField(default=False)
    valida = models.BooleanField(default=False)
    errores_validacion = models.JSONField(default=list, blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    objects = RetencionQuerySet.as_manager()

    class Meta:
        ordering = ["-fecha_emision"]

    def __str__(self):
        return f"{self.numero} - {self.emisor_razon_social}"


class DetalleRetencion(models.Model):
    retencion = models.ForeignKey(Retencion, on_delete=models.CASCADE, related_name="detalles")
    impuesto = models.CharField(max_length=5, choices=CodigoRetencion.Impuesto.choices)
    codigo_retencion = models.ForeignKey(
        CodigoRetencion, null=True, blank=True, on_delete=models.SET_NULL
    )
    base_imponible = models.DecimalField(max_digits=12, decimal_places=2)
    porcentaje = models.DecimalField(max_digits=5, decimal_places=2)
    valor_retenido = models.DecimalField(max_digits=12, decimal_places=2)
    sustento_tipo = models.CharField(max_length=50, blank=True)
    sustento_numero = models.CharField(max_length=20, blank=True)
    sustento_fecha = models.DateField(null=True, blank=True)
    
