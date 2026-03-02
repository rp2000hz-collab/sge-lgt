# SGE-LGT — Sistema de Gestión de Eficiencia Energética
## Panadería La Gran Tolima · Bogotá, Colombia

Aplicación web ligera (Flask + SQLite) para el **registro, seguimiento y análisis**
de producción y consumo energético en una panadería pequeña, alineada con
**ISO 50001:2018** (Sistemas de Gestión de la Energía).

Desarrollada como componente práctico de la tesis de grado en Bioingeniería,
Universidad El Bosque — Bogotá, 2025.

---

## Características

| Módulo | Descripción |
|--------|-------------|
| Registro diario | Captura por turno (Mañana/Tarde/Corrección) con estado borrador/completo |
| Historial | Resumen mensual por producto y área (Panadería / Pastelería) |
| Reporte de producción | KPIs de merma, exportación CSV/XLSX |
| Reporte energético | EnPI, COP/und, cobertura solar, variación vs. LBE (ISO 50001) |
| Mantenimiento | Hoja de vida de 16 equipos, alertas de mantenimiento vencido |
| Tips EE | +600 consejos de eficiencia energética + 250 tips Kaizen/PHVA |
| Exportación | CSV, XLSX y JSON para análisis con IA (protegido por clave de entorno) |

### KPIs energéticos calculados (ISO 50001:2018)
- **EnPI** = kWh neto / (unidades producidas / 1 000)  [kWh/1 000 und]
- **Costo/unidad** = valor recibo COP / unidades vendidas del período
- **Cobertura solar %** = kWh FV generados / kWh totales × 100
- **Variación vs. LBE** = desviación porcentual respecto a la línea base 2024 (3 561 kWh/mes)

---

## Stack tecnológico

- **Backend:** Python 3.11+ · Flask 3.x
- **Base de datos:** SQLite 3 (local, sin servidor externo)
- **Frontend:** Bootstrap 5.3 · Bootstrap Icons · HTML/CSS/JS vanilla
- **Exportación:** openpyxl (XLSX) · csv stdlib (CSV) · json stdlib (JSON)

---

## Instalación rápida

```bash
# 1. Clonar
git clone https://github.com/rp2000hz-collab/sge-lgt.git
cd sge-lgt

# 2. Entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate         # Windows
# source venv/bin/activate   # Linux / Mac

# 3. Dependencias
pip install -r requirements.txt

# 4. Variables de entorno
copy .env.example .env        # Windows
# cp .env.example .env       # Linux / Mac
# Edita .env y define SECRET_KEY y EXPORT_KEY

# 5. Arrancar
python server.py
```

Abre **http://localhost:5000** en el navegador.
Acceso desde celular en la misma red WiFi: usa la IP local que aparece en consola al arrancar.

---

## Estructura del proyecto

```
sge-lgt/
├── server.py               # Flask: rutas y lógica de negocio
├── db.py                   # SQLite: CRUD y consultas
├── tips.py                 # +600 tips de eficiencia energética
├── tips_kaizen.py          # ~250 tips Kaizen, PHVA, 5S, mejora continua
├── requirements.txt
├── .env.example            # Plantilla de variables de entorno
├── .gitignore
├── static/
│   └── css/app.css         # Paleta de colores y estilos custom
└── templates/
    ├── base.html            # Layout base con navbar superior e inferior
    ├── index.html           # Dashboard + tips del día
    ├── registro.html        # Registro diario por turno
    ├── historial.html       # Historial mensual
    ├── mantenimiento.html   # Equipos y alertas
    ├── equipo_form.html     # Formulario de equipo
    ├── mant_historial.html  # Historial de mantenimientos
    ├── reporte_produccion.html   # Reporte productivo con exportación
    ├── reporte_energia.html      # Reporte energético con KPIs ISO 50001
    └── exportar_auth.html        # Autenticación para exportación
```

---

## Base de datos

La BD SQLite (`data/tolima.db`) se crea automáticamente en el primer arranque
con los 16 equipos iniciales precargados.

| Tabla | Descripción |
|-------|-------------|
| `productos` | Catálogo de productos por área con estándar de ingreso |
| `registros` | Producción diaria: inicio, ingreso, ventas, debajas, estado, observaciones |
| `equipos` | 16 equipos con consumo kWh/mes y frecuencia de mantenimiento |
| `mantenimientos` | Log de mantenimientos correctivos/preventivos por equipo |
| `lecturas_energia` | Lecturas del medidor eléctrico y datos del recibo por período |

---

## Variables de entorno

Copia `.env.example` como `.env` y completa los valores:

| Variable | Descripción | Requerida |
|----------|-------------|-----------|
| `SECRET_KEY` | Clave secreta Flask para gestión de sesiones | Sí (producción) |
| `EXPORT_KEY` | Clave para habilitar la exportación de datos | Sí para exportar |

Genera una `SECRET_KEY` segura:
```python
python -c "import secrets; print(secrets.token_hex(32))"
```

---

## Seguridad

- Las credenciales **nunca** están hardcodeadas en el código fuente.
- La clave de exportación vive en variables de entorno (`.env` excluido del repo).
- La base de datos (`data/`) está excluida del repositorio.
- La exportación de datos sensibles (precios, ventas, COP) requiere autenticación por sesión.

---

## Contexto académico

> **"Diseño e Implementación de un Sistema de Gestión de la Energía (SGEn)
> para la Panadería La Gran Tolima bajo la norma ISO 50001:2018"**
>
> Rafael Eduardo Pardo Hernández — Bioingeniería
> Universidad El Bosque, Bogotá, Colombia — 2025
>
> Directores: [pendiente confirmar]
> Normas: ISO 50001:2018 · ISO 9001:2015

---

## Licencia MIT

Copyright (c) 2025 Rafael Eduardo Pardo Hernández

Se concede permiso, de forma gratuita, a cualquier persona que obtenga una copia
de este software y sus archivos de documentación asociados, para utilizar el
software sin restricciones, incluyendo sin limitación los derechos de usar, copiar,
modificar, fusionar, publicar, distribuir, sublicenciar y/o vender copias del
software, con las siguientes condiciones:

El aviso de copyright anterior y este aviso de permiso se incluirán en todas las
copias o partes sustanciales del software.

EL SOFTWARE SE PROPORCIONA "TAL CUAL", SIN GARANTÍA DE NINGÚN TIPO.
