"""
Base de datos SQLite para La Gran Tolima - Sistema de Gestión EE
"""
import sqlite3, os, csv
from datetime import date

DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'tolima.db')
CSV_PATH = os.path.join(os.path.dirname(__file__), '..', 'Indicadores', 'resumen_produccion.csv')

EQUIPOS_INICIALES = [
    # (numero, nombre, marca, area, kwh_mes, freq_mant_dias, observaciones)
    (1,  'Nevecón - Congelador',    'Maquipan',       'Producción',  354.7, 30,  'Liberación térmica alta. Revisar sello de puertas y ventilación.'),
    (2,  'Báscula',                 'Ankor',           'Producción',  13.0,  90,  'No dejar descargar batería completamente.'),
    (3,  'Batidora industrial',     'Hobart D-300',    'Producción',  29.8,  60,  'Lubricar engranajes. Revisar correas.'),
    (4,  'Batidora pequeña',        'KitchenAid KSM5', 'Producción',  7.5,   90,  'Sin observaciones.'),
    (5,  'Horno',                   'Horvipan',        'Producción',  264.0, 30,  'CRÍTICO: fuga de gas + fuga corriente 1A a tierra. Revisar quemadores y sellos.'),
    (6,  'Mojadora / Amasadora',    'Horvipan',        'Producción',  18.0,  30,  'Revisar estado de la masa adherida y limpieza de paletas.'),
    (7,  'Nevera - Congelador',     'Maquipan',        'Cocina',      293.8, 30,  'Liberación térmica 72°C. Limpiar condensador.'),
    (8,  'Máquina Express',         'Monza k K-2P',    'Cocina',      547.0, 15,  'CRÍTICO: malas prácticas con la caldera. Capacitar al personal.'),
    (9,  'Congelador',              'Electrolux',      'Cocina',      50.9,  60,  'Ubicación inapropiada. Revisar ventilación.'),
    (10, 'Licuadora industrial',    'Vitamix VMO100A', 'Cocina',      13.3,  90,  'Sin novedades.'),
    (11, 'Máquina de jugo',         'Inssa LJ18B',     'Cocina',      25.9,  30,  'Motor con operación defectuosa. Revisar.'),
    (12, 'Extractora jugo naranja', 'Tornado TJE-18',  'Cocina',      10.6,  30,  'Malas prácticas: no apagar entre pedidos.'),
    (13, 'Molino',                  'Fiorenzato F5',   'Cocina',      3.2,   60,  'Sin novedades.'),
    (14, 'Nevera de Lácteos',       'Maquipan',        'Servicio',    493.8, 30,  'CRÍTICO: temperatura 75°C, corte en unidad, polvo acumulado.'),
    (15, 'Nevera de Postres',       'Maquipan',        'Servicio',    318.0, 30,  'Revisar sello de puertas.'),
    (16, 'Iluminación LED',         'Sylvana',         'Servicio',    304.1, 180, 'Verificar encendido/apagado oportuno.'),
]


def get_conn():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Crea tablas e inicializa productos y equipos si la DB no existe."""
    conn = get_conn()
    c = conn.cursor()

    c.executescript("""
    CREATE TABLE IF NOT EXISTS productos (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre      TEXT    NOT NULL,
        area        TEXT    NOT NULL,
        std_ingreso INTEGER DEFAULT 0,
        precio_unit INTEGER DEFAULT 0,
        activo      INTEGER DEFAULT 1
    );

    CREATE TABLE IF NOT EXISTS registros (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha       TEXT    NOT NULL,
        producto_id INTEGER NOT NULL,
        inicio      INTEGER DEFAULT 0,
        ingreso     INTEGER DEFAULT 0,
        total_dia   INTEGER DEFAULT 0,
        ventas_und  INTEGER DEFAULT 0,
        final       INTEGER DEFAULT 0,
        debajas     INTEGER DEFAULT 0,
        usuario     TEXT    DEFAULT '',
        observaciones TEXT  DEFAULT '',
        estado      TEXT    DEFAULT 'borrador',
        FOREIGN KEY (producto_id) REFERENCES productos(id)
    );

    CREATE TABLE IF NOT EXISTS equipos (
        id                  INTEGER PRIMARY KEY AUTOINCREMENT,
        numero              INTEGER,
        nombre              TEXT,
        marca               TEXT,
        area                TEXT,
        kwh_mes             REAL    DEFAULT 0,
        freq_mant_dias      INTEGER DEFAULT 90,
        ultimo_mant         TEXT    DEFAULT '',
        observaciones       TEXT    DEFAULT '',
        caracteristicas     TEXT    DEFAULT '',
        contacto_nombre     TEXT    DEFAULT '',
        contacto_telefono   TEXT    DEFAULT '',
        contacto_empresa    TEXT    DEFAULT '',
        numero_serie        TEXT    DEFAULT '',
        fecha_adquisicion   TEXT    DEFAULT '',
        link_ficha          TEXT    DEFAULT ''
    );

    CREATE TABLE IF NOT EXISTS mantenimientos (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        equipo_id   INTEGER NOT NULL,
        fecha       TEXT    NOT NULL,
        tipo        TEXT    DEFAULT 'preventivo',
        descripcion TEXT    DEFAULT '',
        responsable TEXT    DEFAULT '',
        FOREIGN KEY (equipo_id) REFERENCES equipos(id)
    );

    CREATE TABLE IF NOT EXISTS lecturas_energia (
        id           INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha_inicio TEXT    NOT NULL,
        fecha_fin    TEXT    NOT NULL,
        kwh_inicio   REAL    DEFAULT 0,
        kwh_fin      REAL    DEFAULT 0,
        kwh_total    REAL    DEFAULT 0,
        valor_recibo REAL    DEFAULT 0,
        kwh_solar    REAL    DEFAULT 0,
        metodo       TEXT    DEFAULT 'medidor',
        notas        TEXT    DEFAULT ''
    );
    """)

    # Migrar columnas nuevas si la tabla ya existía sin ellas
    cols_equipos = {row[1] for row in c.execute("PRAGMA table_info(equipos)")}
    nuevas_cols_equipos = {
        'caracteristicas':   'TEXT DEFAULT ""',
        'contacto_nombre':   'TEXT DEFAULT ""',
        'contacto_telefono': 'TEXT DEFAULT ""',
        'contacto_empresa':  'TEXT DEFAULT ""',
        'numero_serie':      'TEXT DEFAULT ""',
        'fecha_adquisicion': 'TEXT DEFAULT ""',
        'link_ficha':        'TEXT DEFAULT ""',
    }
    for col, tipo in nuevas_cols_equipos.items():
        if col not in cols_equipos:
            c.execute(f"ALTER TABLE equipos ADD COLUMN {col} {tipo}")

    # Migrar columnas nuevas en registros
    cols_registros = {row[1] for row in c.execute("PRAGMA table_info(registros)")}
    nuevas_cols_registros = {
        'observaciones': 'TEXT DEFAULT ""',
        'estado':        'TEXT DEFAULT "borrador"',
    }
    for col, tipo in nuevas_cols_registros.items():
        if col not in cols_registros:
            c.execute(f"ALTER TABLE registros ADD COLUMN {col} {tipo}")

    # Cargar productos desde CSV si tabla vacía
    count = c.execute("SELECT COUNT(*) FROM productos").fetchone()[0]
    if count == 0 and os.path.exists(CSV_PATH):
        _cargar_productos_csv(c)

    # Cargar equipos si tabla vacía
    eq_count = c.execute("SELECT COUNT(*) FROM equipos").fetchone()[0]
    if eq_count == 0:
        for num, nom, marca, area, kwh, freq, obs in EQUIPOS_INICIALES:
            c.execute(
                "INSERT INTO equipos (numero,nombre,marca,area,kwh_mes,freq_mant_dias,observaciones) VALUES (?,?,?,?,?,?,?)",
                (num, nom, marca, area, kwh, freq, obs)
            )

    conn.commit()
    conn.close()


def _cargar_productos_csv(c):
    """Carga productos únicos desde el CSV de resumen, calculando std_ingreso promedio."""
    from collections import defaultdict
    promedios = defaultdict(list)
    with open(CSV_PATH, encoding='utf-8') as f:
        for row in csv.DictReader(f):
            area = row['Area'].strip()
            prod = row['Producto'].strip()
            try:
                ing = int(row['Ingreso'])
                if ing > 0:
                    promedios[(area, prod)].append(ing)
            except:
                pass

    vistos = set()
    with open(CSV_PATH, encoding='utf-8') as f:
        for row in csv.DictReader(f):
            area = row['Area'].strip()
            prod = row['Producto'].strip()
            key = (area, prod)
            if key in vistos:
                continue
            vistos.add(key)
            vals = promedios.get(key, [])
            std = int(sum(vals)/len(vals)) if vals else 0
            c.execute(
                "INSERT INTO productos (nombre, area, std_ingreso) VALUES (?,?,?)",
                (prod, area, std)
            )


# ── CRUD productos ─────────────────────────────────────────────────────────────

def get_productos(area=None):
    conn = get_conn()
    if area:
        rows = conn.execute(
            "SELECT * FROM productos WHERE area=? AND activo=1 ORDER BY nombre",
            (area,)
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM productos WHERE activo=1 ORDER BY area, nombre"
        ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def add_producto(nombre, area, std_ingreso=0, precio_unit=0):
    conn = get_conn()
    conn.execute(
        "INSERT INTO productos (nombre,area,std_ingreso,precio_unit) VALUES (?,?,?,?)",
        (nombre.strip(), area.strip(), std_ingreso, precio_unit)
    )
    conn.commit()
    conn.close()


def update_producto(pid, std_ingreso, precio_unit):
    conn = get_conn()
    conn.execute(
        "UPDATE productos SET std_ingreso=?, precio_unit=? WHERE id=?",
        (std_ingreso, precio_unit, pid)
    )
    conn.commit()
    conn.close()


# ── CRUD registros ─────────────────────────────────────────────────────────────

def guardar_turno(fecha, filas, turno, usuario='', estado='borrador'):
    """
    Guarda solo los campos del turno indicado, sin borrar los del otro turno.
    turno: 'manana'  → actualiza inicio, ingreso
           'tarde'   → actualiza final, debajas
           'todo'    → actualiza todos los campos (corrección)
    filas: list de dict con producto_id y los campos relevantes
    estado: 'borrador' | 'completo'
    """
    conn = get_conn()
    for f in filas:
        pid = f['producto_id']
        existing = conn.execute(
            "SELECT * FROM registros WHERE fecha=? AND producto_id=?",
            (fecha, pid)
        ).fetchone()

        def v(k): return int(f.get(k) or 0)
        obs = f.get('observaciones', '') or ''

        if existing:
            ex = dict(existing)
            if turno == 'manana':
                inicio  = v('inicio')
                ingreso = v('ingreso')
                final   = ex['final']
                debajas = ex['debajas']
                obs     = obs or ex.get('observaciones', '')
            elif turno == 'tarde':
                inicio  = ex['inicio']
                ingreso = ex['ingreso']
                final   = v('final')
                debajas = v('debajas')
                obs     = obs or ex.get('observaciones', '')
            else:  # todo / corrección
                inicio  = v('inicio')
                ingreso = v('ingreso')
                final   = v('final')
                debajas = v('debajas')
            total  = inicio + ingreso
            ventas = max(0, total - final - debajas)
            conn.execute("""
                UPDATE registros
                SET inicio=?, ingreso=?, final=?, debajas=?,
                    total_dia=?, ventas_und=?, usuario=?,
                    observaciones=?, estado=?
                WHERE fecha=? AND producto_id=?
            """, (inicio, ingreso, final, debajas, total, ventas,
                  usuario, obs, estado, fecha, pid))
        else:
            inicio  = v('inicio')  if turno in ('manana', 'todo') else 0
            ingreso = v('ingreso') if turno in ('manana', 'todo') else 0
            final   = v('final')   if turno in ('tarde',  'todo') else 0
            debajas = v('debajas') if turno in ('tarde',  'todo') else 0
            total  = inicio + ingreso
            ventas = max(0, total - final - debajas)
            conn.execute("""
                INSERT INTO registros
                (fecha,producto_id,inicio,ingreso,total_dia,ventas_und,
                 final,debajas,usuario,observaciones,estado)
                VALUES (?,?,?,?,?,?,?,?,?,?,?)
            """, (fecha, pid, inicio, ingreso, total, ventas,
                  final, debajas, usuario, obs, estado))

    conn.commit()
    conn.close()


def guardar_registros(fecha, filas, usuario=''):
    """Compatibilidad — guarda todos los campos (equivale a turno='todo')."""
    guardar_turno(fecha, filas, turno='todo', usuario=usuario)


def get_registros_fecha(fecha):
    conn = get_conn()
    rows = conn.execute("""
        SELECT r.*, p.nombre, p.area, p.precio_unit
        FROM registros r JOIN productos p ON r.producto_id=p.id
        WHERE r.fecha=?
        ORDER BY p.area, p.nombre
    """, (fecha,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_resumen_mensual(anio, mes):
    conn = get_conn()
    rows = conn.execute("""
        SELECT p.nombre, p.area,
               SUM(r.inicio)     as inicio,
               SUM(r.ingreso)    as ingreso,
               SUM(r.total_dia)  as total,
               SUM(r.ventas_und) as ventas,
               SUM(r.final)      as final,
               SUM(r.debajas)    as debajas,
               COUNT(DISTINCT r.fecha) as dias
        FROM registros r JOIN productos p ON r.producto_id=p.id
        WHERE strftime('%Y',r.fecha)=? AND strftime('%m',r.fecha)=?
          AND (r.ingreso>0 OR r.inicio>0)
        GROUP BY p.id
        ORDER BY p.area, p.nombre
    """, (str(anio), f"{int(mes):02d}")).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_dias_registrados(anio, mes):
    conn = get_conn()
    rows = conn.execute("""
        SELECT DISTINCT fecha FROM registros
        WHERE strftime('%Y',fecha)=? AND strftime('%m',fecha)=?
        ORDER BY fecha
    """, (str(anio), f"{int(mes):02d}")).fetchall()
    conn.close()
    return [r['fecha'] for r in rows]


# ── CRUD equipos / mantenimiento ───────────────────────────────────────────────

def get_equipos():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM equipos ORDER BY area, nombre").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_equipo(eid):
    conn = get_conn()
    row = conn.execute("SELECT * FROM equipos WHERE id=?", (eid,)).fetchone()
    conn.close()
    return dict(row) if row else None


def log_mantenimiento(equipo_id, fecha, tipo, descripcion, responsable):
    conn = get_conn()
    conn.execute(
        "INSERT INTO mantenimientos (equipo_id,fecha,tipo,descripcion,responsable) VALUES (?,?,?,?,?)",
        (equipo_id, fecha, tipo, descripcion, responsable)
    )
    # Actualizar fecha último mantenimiento
    conn.execute(
        "UPDATE equipos SET ultimo_mant=? WHERE id=?",
        (fecha, equipo_id)
    )
    conn.commit()
    conn.close()


def get_mantenimientos(equipo_id):
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM mantenimientos WHERE equipo_id=? ORDER BY fecha DESC",
        (equipo_id,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_alertas_mantenimiento():
    """Equipos con mantenimiento vencido o próximo (7 días)."""
    from datetime import datetime, timedelta
    hoy = date.today()
    conn = get_conn()
    rows = conn.execute("SELECT * FROM equipos").fetchall()
    conn.close()
    alertas = []
    for eq in rows:
        eq = dict(eq)
        ult = eq.get('ultimo_mant', '')
        freq = eq.get('freq_mant_dias', 90)
        if ult:
            try:
                d_ult = datetime.strptime(ult, '%Y-%m-%d').date()
                d_prox = d_ult + timedelta(days=freq)
                dias_rest = (d_prox - hoy).days
                eq['proximo_mant'] = str(d_prox)
                eq['dias_restantes'] = dias_rest
                if dias_rest <= 7:
                    eq['alerta'] = 'vencido' if dias_rest < 0 else 'proximo'
                    alertas.append(eq)
            except:
                pass
        else:
            eq['proximo_mant'] = 'Sin registro'
            eq['dias_restantes'] = -999
            eq['alerta'] = 'sin_registro'
            alertas.append(eq)
    return sorted(alertas, key=lambda x: x['dias_restantes'])


def add_equipo(data: dict):
    """Agrega un equipo nuevo. data = dict con los campos del formulario."""
    conn = get_conn()
    conn.execute("""
        INSERT INTO equipos
        (nombre, marca, area, kwh_mes, freq_mant_dias, numero_serie,
         fecha_adquisicion, caracteristicas, contacto_nombre,
         contacto_telefono, contacto_empresa, link_ficha, observaciones)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        data.get('nombre', '').strip(),
        data.get('marca', '').strip(),
        data.get('area', '').strip(),
        float(data.get('kwh_mes') or 0),
        int(data.get('freq_mant_dias') or 90),
        data.get('numero_serie', '').strip(),
        data.get('fecha_adquisicion', '').strip(),
        data.get('caracteristicas', '').strip(),
        data.get('contacto_nombre', '').strip(),
        data.get('contacto_telefono', '').strip(),
        data.get('contacto_empresa', '').strip(),
        data.get('link_ficha', '').strip(),
        data.get('observaciones', '').strip(),
    ))
    conn.commit()
    conn.close()


def update_equipo(eid: int, data: dict):
    """Actualiza los campos de un equipo existente."""
    conn = get_conn()
    conn.execute("""
        UPDATE equipos SET
            nombre=?, marca=?, area=?, kwh_mes=?, freq_mant_dias=?,
            numero_serie=?, fecha_adquisicion=?, caracteristicas=?,
            contacto_nombre=?, contacto_telefono=?, contacto_empresa=?,
            link_ficha=?, observaciones=?
        WHERE id=?
    """, (
        data.get('nombre', '').strip(),
        data.get('marca', '').strip(),
        data.get('area', '').strip(),
        float(data.get('kwh_mes') or 0),
        int(data.get('freq_mant_dias') or 90),
        data.get('numero_serie', '').strip(),
        data.get('fecha_adquisicion', '').strip(),
        data.get('caracteristicas', '').strip(),
        data.get('contacto_nombre', '').strip(),
        data.get('contacto_telefono', '').strip(),
        data.get('contacto_empresa', '').strip(),
        data.get('link_ficha', '').strip(),
        data.get('observaciones', '').strip(),
        eid,
    ))
    conn.commit()
    conn.close()


# ── Consultas para reportes ────────────────────────────────────────────────────

def get_registros_rango(fecha_ini, fecha_fin, area=''):
    """Retorna registros entre dos fechas (inclusive), con datos de producto."""
    conn = get_conn()
    if area:
        rows = conn.execute("""
            SELECT r.fecha, p.area, p.nombre, p.precio_unit,
                   r.inicio, r.ingreso, r.total_dia, r.ventas_und,
                   r.final, r.debajas, r.observaciones, r.estado, r.usuario
            FROM registros r JOIN productos p ON r.producto_id=p.id
            WHERE r.fecha BETWEEN ? AND ? AND p.area=?
            ORDER BY r.fecha, p.area, p.nombre
        """, (fecha_ini, fecha_fin, area)).fetchall()
    else:
        rows = conn.execute("""
            SELECT r.fecha, p.area, p.nombre, p.precio_unit,
                   r.inicio, r.ingreso, r.total_dia, r.ventas_und,
                   r.final, r.debajas, r.observaciones, r.estado, r.usuario
            FROM registros r JOIN productos p ON r.producto_id=p.id
            WHERE r.fecha BETWEEN ? AND ?
            ORDER BY r.fecha, p.area, p.nombre
        """, (fecha_ini, fecha_fin)).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_resumen_rango(fecha_ini, fecha_fin, area=''):
    """Resumen agrupado por producto para un rango de fechas."""
    conn = get_conn()
    base_query = """
        SELECT p.nombre, p.area, p.precio_unit,
               SUM(r.ingreso)    as ingreso,
               SUM(r.total_dia)  as total,
               SUM(r.ventas_und) as ventas,
               SUM(r.debajas)    as debajas,
               COUNT(DISTINCT r.fecha) as dias
        FROM registros r JOIN productos p ON r.producto_id=p.id
        WHERE r.fecha BETWEEN ? AND ?
          AND (r.ingreso>0 OR r.inicio>0)
        {area_filter}
        GROUP BY p.id
        ORDER BY ventas DESC
    """
    if area:
        rows = conn.execute(
            base_query.format(area_filter='AND p.area=?'),
            (fecha_ini, fecha_fin, area)
        ).fetchall()
    else:
        rows = conn.execute(
            base_query.format(area_filter=''),
            (fecha_ini, fecha_fin)
        ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_totales_rango(fecha_ini, fecha_fin):
    """Totales de unidades y ventas para el período."""
    conn = get_conn()
    row = conn.execute("""
        SELECT COALESCE(SUM(r.ingreso), 0)    as total_ingreso,
               COALESCE(SUM(r.ventas_und), 0) as total_ventas,
               COALESCE(SUM(r.debajas), 0)    as total_debajas
        FROM registros r
        WHERE r.fecha BETWEEN ? AND ?
    """, (fecha_ini, fecha_fin)).fetchone()
    conn.close()
    return dict(row) if row else {'total_ingreso': 0, 'total_ventas': 0, 'total_debajas': 0}


# ── Lecturas de energía ────────────────────────────────────────────────────────

def guardar_lectura_energia(data: dict):
    """Inserta una nueva lectura de energía."""
    fecha_ini  = data.get('fecha_inicio', '')
    fecha_fin  = data.get('fecha_fin', '')
    metodo     = data.get('metodo', 'medidor')
    kwh_inicio = float(data.get('kwh_inicio') or 0)
    kwh_fin    = float(data.get('kwh_fin') or 0)
    kwh_solar  = float(data.get('kwh_solar') or 0)
    val_recibo = float(data.get('valor_recibo') or 0)
    notas      = data.get('notas', '')

    if metodo == 'medidor':
        kwh_total = round(kwh_fin - kwh_inicio, 2)
    else:
        kwh_total = float(data.get('kwh_total') or 0)

    conn = get_conn()
    conn.execute("""
        INSERT INTO lecturas_energia
        (fecha_inicio, fecha_fin, kwh_inicio, kwh_fin, kwh_total,
         valor_recibo, kwh_solar, metodo, notas)
        VALUES (?,?,?,?,?,?,?,?,?)
    """, (fecha_ini, fecha_fin, kwh_inicio, kwh_fin, kwh_total,
          val_recibo, kwh_solar, metodo, notas))
    conn.commit()
    lid = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
    conn.close()
    return lid


def get_lecturas_energia(limit=12):
    """Retorna las últimas N lecturas de energía."""
    conn = get_conn()
    rows = conn.execute("""
        SELECT * FROM lecturas_energia
        ORDER BY fecha_fin DESC LIMIT ?
    """, (limit,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_lectura_by_id(lid):
    conn = get_conn()
    row = conn.execute("SELECT * FROM lecturas_energia WHERE id=?", (lid,)).fetchone()
    conn.close()
    return dict(row) if row else None


def get_lectura_anterior(fecha_ini_actual):
    """Retorna la lectura inmediatamente anterior al período actual."""
    conn = get_conn()
    row = conn.execute("""
        SELECT * FROM lecturas_energia
        WHERE fecha_fin < ?
        ORDER BY fecha_fin DESC LIMIT 1
    """, (fecha_ini_actual,)).fetchone()
    conn.close()
    return dict(row) if row else None
