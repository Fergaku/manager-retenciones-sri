# manager-retenciones-sri
Proyecto de manager de retenciones del SRI haciendo uso de python y django/php laravel

## Metodologia
Se hizo aplicacion de programa Python Django para crear sistema de retenciones
- Se hace aplicacion de PostgreSQL para la base de datos del programa.

## Diseño
Aplicación de plantilla del SRI para recoger retenciones de txt/csv de las páginas del SRI
Vinculación del API de SRI para obtener rápidamente las retenciones (TODO)


# Retenciones SRI Manager

Aplicación web en **Django** para registrar, validar y consultar los comprobantes de retención del SRI (Ecuador) que entregan las compañías. Lee los PDF descargados del portal del SRI, comprueba la coherencia interna del comprobante y calcula totales por mes e impuesto.

> Proyecto en desarrollo. El estado de cada etapa está en la tabla de abajo.

## Estado del proyecto

| Hito | Descripción | Estado |
|---|---|---|
| 0 | Esqueleto de Django y conexión a PostgreSQL | ✅ Hecho |
| 1 | Modelos de datos y panel de administración | 🚧 En curso |
| 2 | Validador de coherencia (clave de acceso, cálculos) | ⏳ Pendiente |
| 3 | Extracción de datos desde PDF | ⏳ Pendiente |
| 4 | Flujo web: subir PDF, revisar y guardar | ⏳ Pendiente |
| 5 | Listado, reportes por mes y exportación a CSV | ⏳ Pendiente |
| 6 | Documentación, pruebas automáticas y capturas | ⏳ Pendiente |

## Qué hará

- **Un solo flujo con tres entradas:** subir un PDF, llenar un formulario o (más adelante) importar un CSV. Todas pasan por la misma validación antes de guardarse.
- **Validación interna** del comprobante: clave de acceso de 49 dígitos con dígito verificador, coincidencia con los datos del comprobante y cálculo de cada valor retenido.
- **Pantalla de revisión** para corregir lo que se extrajo del PDF antes de guardar.
- **Retenciones anuladas** en el portal: se conservan, pero no cuentan en totales ni reportes.
- **Reportes** de lo retenido por mes e impuesto (renta e IVA).

## Tecnologías

Python 3.10+, Django, PostgreSQL, pdfplumber (previsto).

## Cómo ejecutarlo en local

```bash
git clone https://github.com/<usuario>/retenciones-sri-django.git
cd retenciones-sri-django

python -m venv venv
source venv/bin/activate          # PowerShell: venv\Scripts\Activate.ps1
pip install -r requirements.txt

cp .env.example .env              # completar con los datos de tu base PostgreSQL
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver        # http://127.0.0.1:8000/admin
```

Pruebas automáticas (requieren un usuario de PostgreSQL con permiso para crear bases de datos):

```bash
python manage.py test retenciones
```

## Estructura

```
config/                 configuración de Django
retenciones/
├── models.py           Retencion, DetalleRetencion, CodigoRetencion
├── services/           lógica de negocio (datos, validador, extractor de PDF)
└── tests/              pruebas automáticas
samples/                muestras ficticias para pruebas
```

## Datos y privacidad

Los comprobantes reales no se suben al repositorio (ver `.gitignore`). La carpeta `samples/` contiene únicamente datos ficticios.

## Licencia

MIT. Ver [LICENSE](LICENSE).
