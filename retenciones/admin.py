from django.contrib import admin

# Register your models here.

from .models import CodigoRetencion, DetalleRetencion, Retencion


class DetalleInline(admin.TabularInline):
    model = DetalleRetencion
    extra = 0


@admin.register(Retencion)
class RetencionAdmin(admin.ModelAdmin):
    list_display = ("numero", "emisor_razon_social", "fecha_emision",
                    "ejercicio_fiscal", "estado", "revisada", "valida")
    list_filter = ("estado", "ejercicio_fiscal", "origen", "revisada")
    search_fields = ("numero", "clave_acceso", "emisor_razon_social", "emisor_ruc")
    inlines = [DetalleInline]


admin.site.register(CodigoRetencion)