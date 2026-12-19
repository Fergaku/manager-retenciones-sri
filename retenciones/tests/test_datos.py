"""Tests de los objetos de datos (Python puro: no tocan la base de datos)."""
import unittest
from datetime import date, datetime
from decimal import Decimal

from retenciones.services.datos import (
    IVA,
    ORIGEN_PDF,
    RENTA,
    DatosDetalle,
    DatosRetencion,
)


def crear_retencion(**cambios):
    """Retención ficticia mínima; cada test cambia solo lo que le interesa."""
    datos = dict(
        clave_acceso="0" * 49,
        numero="001-002-123456789",
        fecha_emision=date(2025, 4, 9),
        fecha_autorizacion=datetime(2025, 4, 10, 5, 28, 18),
        ejercicio_fiscal="04/2025",
        emisor_ruc="1790000000001",
        emisor_razon_social="EMPRESA EJEMPLO S.A.",
        sujeto_identificacion="0900000000001",
        sujeto_razon_social="CONTRIBUYENTE EJEMPLO",
    )
    datos.update(cambios)
    return DatosRetencion(**datos)


def detalle_renta():
    return DatosDetalle(RENTA, Decimal("429.50"), Decimal("2.00"), Decimal("8.59"))


def detalle_iva():
    return DatosDetalle(IVA, Decimal("64.57"), Decimal("10.00"), Decimal("6.46"))


class DatosRetencionTests(unittest.TestCase):
    def test_serie_y_secuencial_salen_del_numero(self):
        retencion = crear_retencion(numero="001-002-123456789")
        self.assertEqual(retencion.serie, "001002")
        self.assertEqual(retencion.secuencial, "123456789")

    def test_origen_por_defecto_es_pdf(self):
        self.assertEqual(crear_retencion().origen, ORIGEN_PDF)

    def test_total_retenido_suma_todos_los_detalles(self):
        retencion = crear_retencion(detalles=[detalle_renta(), detalle_iva()])
        self.assertEqual(retencion.total_retenido, Decimal("15.05"))

    def test_total_por_impuesto(self):
        retencion = crear_retencion(detalles=[detalle_renta(), detalle_iva()])
        self.assertEqual(retencion.total_impuesto(RENTA), Decimal("8.59"))
        self.assertEqual(retencion.total_impuesto(IVA), Decimal("6.46"))

    def test_total_sin_detalles_es_cero(self):
        retencion = crear_retencion()
        self.assertEqual(retencion.total_retenido, Decimal("0.00"))
        self.assertEqual(retencion.total_impuesto(RENTA), Decimal("0.00"))

    def test_cada_retencion_tiene_su_propia_lista_de_detalles(self):
        primera = crear_retencion()
        segunda = crear_retencion()
        primera.detalles.append(detalle_renta())
        self.assertEqual(segunda.detalles, [])


if __name__ == "__main__":
    unittest.main()