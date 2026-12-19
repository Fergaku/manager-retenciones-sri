"""Objetos de datos intermedios del flujo de retenciones.

Todas las entradas (PDF, CSV, formulario manual) producen un DatosRetencion.
El validador lo revisa y la función de guardado lo convierte en modelos.

Este módulo es Python puro: no importa Django, así que se prueba sin base de datos.
"""
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal

# Estos valores deben coincidir con las opciones de los modelos (models.py)
RENTA = "RENTA"
IVA = "IVA"
IMPUESTOS = (RENTA, IVA)

ORIGEN_PDF = "pdf"
ORIGEN_MANUAL = "manual"
ORIGEN_CSV = "csv"
ORIGENES = (ORIGEN_PDF, ORIGEN_MANUAL, ORIGEN_CSV)

CERO = Decimal("0.00")


@dataclass
class DatosDetalle:
    """Una línea de impuesto de la retención (una fila de la tabla del PDF).

    Los importes se crean siempre desde texto, Decimal("8.59"), nunca desde float.
    """

    impuesto: str                       # RENTA | IVA
    base_imponible: Decimal
    porcentaje: Decimal
    valor_retenido: Decimal
    sustento_tipo: str = ""             # por ejemplo "OTROS"
    sustento_numero: str = ""           # 15 dígitos
    sustento_fecha: date | None = None


@dataclass
class DatosRetencion:
    """Una retención completa, venga del PDF, del CSV o del formulario."""

    clave_acceso: str
    numero: str                         # 001-002-123456789
    fecha_emision: date
    fecha_autorizacion: datetime | None
    ejercicio_fiscal: str               # MM/AAAA
    emisor_ruc: str
    emisor_razon_social: str
    sujeto_identificacion: str
    sujeto_razon_social: str
    origen: str = ORIGEN_PDF
    detalles: list[DatosDetalle] = field(default_factory=list)

    @property
    def serie(self) -> str:
        """Establecimiento + punto de emisión sin guion (6 dígitos), como en la clave de acceso."""
        return self.numero.replace("-", "")[:6]

    @property
    def secuencial(self) -> str:
        """Secuencial (9 dígitos), como en la clave de acceso."""
        return self.numero.replace("-", "")[6:]

    @property
    def total_retenido(self) -> Decimal:
        return sum((d.valor_retenido for d in self.detalles), CERO)

    def total_impuesto(self, impuesto: str) -> Decimal:
        """Total retenido de un solo impuesto (RENTA o IVA)."""
        return sum((d.valor_retenido for d in self.detalles if d.impuesto == impuesto), CERO)