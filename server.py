"""
La Gran Tolima — Sistema de Gestión de Eficiencia Energética
Flask server — corre en el PC, se accede desde celulares por WiFi
"""
import io, csv, json, functools, os
from flask import (Flask, render_template, request, jsonify,
                   redirect, url_for, flash, session,
                   Response, make_response)
from datetime import date, datetime
import db
import tips as tips_db
import tips_kaizen

app = Flask(__name__)
# SECRET_KEY: carga desde variable de entorno. En producción, usa una clave larga y aleatoria.
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-change-in-production')

# EXPORT_KEY: clave para descargar datos. Configúrala en tu archivo .env o variable de entorno.
# Si no está configurada, la exportación queda deshabilitada.
EXPORT_KEY = os.environ.get('EXPORT_KEY', '')
LBE_2024   = 3561.0   # kWh/mes — línea base eléctrica 2024 (diagnóstico tesis)

if not EXPORT_KEY:
    print("  [AVISO] EXPORT_KEY no configurada. La exportación estará deshabilitada.")
    print("  [AVISO] Configúrala en .env: EXPORT_KEY=tu_clave_secreta")

# ── Init DB al arrancar ────────────────────────────────────────────────────────
db.init_db()


# ── Decorador de autenticación para exportación ────────────────────────────────
def require_export_auth(f):
    @functools.wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('export_auth'):
            next_url = request.url
            flash('Introduce la clave para exportar datos.', 'warning')
            return redirect(url_for('exportar_auth', next=next_url))
        return f(*args, **kwargs)
    return decorated


# ── Dashboard ──────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    hoy = date.today()
    alertas    = db.get_alertas_mantenimiento()
    reg_hoy    = db.get_registros_fecha(str(hoy))
    total_und  = sum(r['ventas_und'] for r in reg_hoy)
    areas_hoy  = {}
    for r in reg_hoy:
        a = r['area']
        areas_hoy[a] = areas_hoy.get(a, 0) + r['ingreso']
    tip        = tips_db.get_tip_aleatorio()
    tip_kaizen = tips_kaizen.get_tip_kaizen_aleatorio()
    return render_template('index.html',
        hoy=hoy, alertas=alertas, reg_hoy=reg_hoy,
        total_und=total_und, areas_hoy=areas_hoy,
        n_alertas=len(alertas), tip=tip, tip_kaizen=tip_kaizen
    )


# ── Registro diario ────────────────────────────────────────────────────────────
@app.route('/registro')
def registro():
    area   = request.args.get('area', 'Panaderia')
    fecha  = request.args.get('fecha', str(date.today()))
    turno  = request.args.get('turno', 'manana')
    productos       = db.get_productos(area)
    reg_existentes  = {r['producto_id']: r for r in db.get_registros_fecha(fecha)}
    return render_template('registro.html',
        area=area, fecha=fecha, turno=turno,
        productos=productos, reg_existentes=reg_existentes
    )


@app.route('/registro/guardar', methods=['POST'])
def guardar_registro():
    fecha   = request.form.get('fecha', str(date.today()))
    area    = request.form.get('area', '')
    turno   = request.form.get('turno', 'todo')
    usuario = request.form.get('usuario', '')
    estado  = request.form.get('estado_form', 'completo')
    productos = db.get_productos(area)

    campos_manana = ('inicio', 'ingreso')
    campos_tarde  = ('final', 'debajas')
    campos_todo   = campos_manana + campos_tarde
    campos_activos = campos_todo if turno == 'todo' else (
        campos_manana if turno == 'manana' else campos_tarde
    )

    filas = []
    for p in productos:
        pid  = p['id']
        vals = {c: request.form.get(f'{c}_{pid}', '') for c in campos_activos}
        obs  = request.form.get(f'observaciones_{pid}', '')
        if any(v.strip() for v in vals.values()) or obs.strip():
            vals['producto_id']    = pid
            vals['observaciones']  = obs
            filas.append(vals)

    if filas:
        db.guardar_turno(fecha, filas, turno, usuario, estado)
        turno_label = {'manana': 'Mañana', 'tarde': 'Tarde', 'todo': 'Completo'}.get(turno, turno)
        est_label   = 'borrador' if estado == 'borrador' else 'completo'
        flash(f'Turno {turno_label} guardado como {est_label}: {len(filas)} productos — {fecha}', 'success')
    else:
        flash('No ingresaste ningún dato.', 'warning')
    return redirect(url_for('registro', area=area, fecha=fecha, turno=turno))


@app.route('/registro/nuevo_producto', methods=['POST'])
def nuevo_producto():
    nombre = request.form.get('nombre', '').strip()
    area   = request.form.get('area', '').strip()
    std    = int(request.form.get('std_ingreso', 0) or 0)
    precio = int(request.form.get('precio_unit', 0) or 0)
    if nombre and area:
        db.add_producto(nombre, area, std, precio)
        flash(f'Producto "{nombre}" agregado.', 'success')
    return redirect(url_for('registro', area=area))


# ── Historial ──────────────────────────────────────────────────────────────────
@app.route('/historial')
def historial():
    hoy  = date.today()
    anio = int(request.args.get('anio', hoy.year))
    mes  = int(request.args.get('mes',  hoy.month))
    area = request.args.get('area', '')
    datos = db.get_resumen_mensual(anio, mes)
    if area:
        datos = [d for d in datos if d['area'] == area]
    dias           = db.get_dias_registrados(anio, mes)
    total_ingreso  = sum(d['ingreso'] for d in datos)
    total_ventas   = sum(d['ventas']  for d in datos)
    return render_template('historial.html',
        datos=datos, anio=anio, mes=mes, area=area, dias=dias,
        total_ingreso=total_ingreso, total_ventas=total_ventas,
        meses_es=['', 'Enero','Febrero','Marzo','Abril','Mayo','Junio',
                  'Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre']
    )


# ── Mantenimiento ──────────────────────────────────────────────────────────────
@app.route('/mantenimiento')
def mantenimiento():
    equipos = db.get_equipos()
    alertas = db.get_alertas_mantenimiento()
    return render_template('mantenimiento.html', equipos=equipos, alertas=alertas)


@app.route('/mantenimiento/log', methods=['POST'])
def log_mant():
    equipo_id   = request.form.get('equipo_id')
    fecha       = request.form.get('fecha', str(date.today()))
    tipo        = request.form.get('tipo', 'preventivo')
    descripcion = request.form.get('descripcion', '')
    responsable = request.form.get('responsable', '')
    db.log_mantenimiento(int(equipo_id), fecha, tipo, descripcion, responsable)
    flash('Mantenimiento registrado.', 'success')
    return redirect(url_for('mantenimiento'))


@app.route('/mantenimiento/historial/<int:eid>')
def mant_historial(eid):
    equipo = db.get_equipo(eid)
    logs   = db.get_mantenimientos(eid)
    return render_template('mant_historial.html', equipo=equipo, logs=logs)


@app.route('/equipos/nuevo', methods=['GET', 'POST'])
def equipo_nuevo():
    if request.method == 'POST':
        db.add_equipo(request.form)
        flash(f'Equipo "{request.form.get("nombre")}" agregado.', 'success')
        return redirect(url_for('mantenimiento'))
    return render_template('equipo_form.html', equipo=None, titulo='Agregar equipo')


@app.route('/equipos/editar/<int:eid>', methods=['GET', 'POST'])
def equipo_editar(eid):
    equipo = db.get_equipo(eid)
    if not equipo:
        flash('Equipo no encontrado.', 'danger')
        return redirect(url_for('mantenimiento'))
    if request.method == 'POST':
        db.update_equipo(eid, request.form)
        flash('Equipo actualizado.', 'success')
        return redirect(url_for('mantenimiento'))
    return render_template('equipo_form.html', equipo=equipo, titulo='Editar equipo')


# ── API JSON ───────────────────────────────────────────────────────────────────
@app.route('/api/productos/<area>')
def api_productos(area):
    return jsonify(db.get_productos(area))


@app.route('/api/registro/<fecha>')
def api_registro(fecha):
    return jsonify(db.get_registros_fecha(fecha))


# ═══════════════════════════════════════════════════════════════════════════════
# REPORTES
# ═══════════════════════════════════════════════════════════════════════════════

@app.route('/reportes/produccion')
def reporte_produccion():
    hoy = date.today()
    # Parámetros de filtro
    fecha_ini = request.args.get('fecha_ini', hoy.replace(day=1).isoformat())
    fecha_fin = request.args.get('fecha_fin', hoy.isoformat())
    area      = request.args.get('area', '')
    tipo      = request.args.get('tipo', 'simple')

    datos    = []
    totales  = {}
    top5     = []
    por_area = {}

    if request.args.get('fecha_ini'):  # Solo consultar si hay filtro activo
        datos   = db.get_resumen_rango(fecha_ini, fecha_fin, area)
        totales = db.get_totales_rango(fecha_ini, fecha_fin)

        if datos:
            top5 = sorted(datos, key=lambda x: x['ventas'], reverse=True)[:5]
            for d in datos:
                a = d['area']
                por_area[a] = por_area.get(a, 0) + d['ventas']

    return render_template('reporte_produccion.html',
        fecha_ini=fecha_ini, fecha_fin=fecha_fin,
        area=area, tipo=tipo, datos=datos,
        totales=totales, top5=top5, por_area=por_area,
        consultado=bool(request.args.get('fecha_ini'))
    )


@app.route('/reportes/energia', methods=['GET', 'POST'])
def reporte_energia():
    kpis     = None
    lectura  = None
    anterior = None

    if request.method == 'POST':
        lid      = db.guardar_lectura_energia(request.form)
        lectura  = db.get_lectura_by_id(lid)
        anterior = db.get_lectura_anterior(lectura['fecha_inicio'])

        # Producción del período
        tots = db.get_totales_rango(lectura['fecha_inicio'], lectura['fecha_fin'])
        total_ventas = tots['total_ventas'] or 0

        kwh_neto   = round(lectura['kwh_total'] - lectura['kwh_solar'], 2)
        pct_solar  = round(lectura['kwh_solar'] / lectura['kwh_total'] * 100, 1) if lectura['kwh_total'] > 0 else 0
        enpi       = round(kwh_neto / (total_ventas / 1000), 2) if total_ventas > 1000 else None
        costo_und  = round(lectura['valor_recibo'] / total_ventas, 1) if (total_ventas > 0 and lectura['valor_recibo'] > 0) else None

        # Variación vs. período anterior
        var_anterior = None
        if anterior and anterior.get('kwh_total', 0) > 0:
            var_anterior = round((kwh_neto - anterior['kwh_total']) / anterior['kwh_total'] * 100, 1)

        # Variación vs. LBE 2024
        dias_periodo = max(1, (datetime.strptime(lectura['fecha_fin'], '%Y-%m-%d') -
                               datetime.strptime(lectura['fecha_inicio'], '%Y-%m-%d')).days + 1)
        kwh_mes_equiv  = round(kwh_neto * 30 / dias_periodo, 1)
        var_lbe        = round((kwh_mes_equiv - LBE_2024) / LBE_2024 * 100, 1)

        kpis = {
            'kwh_neto':     kwh_neto,
            'kwh_solar':    lectura['kwh_solar'],
            'pct_solar':    pct_solar,
            'enpi':         enpi,
            'costo_und':    costo_und,
            'total_ventas': total_ventas,
            'var_anterior': var_anterior,
            'var_lbe':      var_lbe,
            'kwh_mes_equiv': kwh_mes_equiv,
            'lbe_2024':     LBE_2024,
            'lid':          lid,
        }
        flash('Reporte energético generado y guardado.', 'success')

    lecturas_hist = db.get_lecturas_energia(limit=12)
    return render_template('reporte_energia.html',
        kpis=kpis, lectura=lectura, anterior=anterior,
        lecturas_hist=lecturas_hist,
        hoy=str(date.today())
    )


@app.route('/reportes/energia/historial')
def energia_historial():
    lecturas = db.get_lecturas_energia(limit=50)
    return render_template('reporte_energia.html',
        kpis=None, lectura=None, anterior=None,
        lecturas_hist=lecturas, hoy=str(date.today())
    )


# ═══════════════════════════════════════════════════════════════════════════════
# EXPORTACIÓN (protegida con clave)
# ═══════════════════════════════════════════════════════════════════════════════

@app.route('/exportar', methods=['GET', 'POST'])
def exportar_auth():
    next_url = request.args.get('next', url_for('reporte_produccion'))
    if request.method == 'POST':
        clave = request.form.get('clave', '').strip()
        if clave == EXPORT_KEY:
            session['export_auth'] = True
            return redirect(next_url)
        flash('Clave incorrecta.', 'danger')
    return render_template('exportar_auth.html', next_url=next_url)


@app.route('/exportar/produccion/csv')
@require_export_auth
def exportar_produccion_csv():
    fecha_ini = request.args.get('fecha_ini', date.today().replace(day=1).isoformat())
    fecha_fin = request.args.get('fecha_fin', str(date.today()))
    area      = request.args.get('area', '')
    datos     = db.get_registros_rango(fecha_ini, fecha_fin, area)

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Fecha', 'Área', 'Producto', 'Inicio', 'Ingreso', 'Total día',
                     'Ventas', 'Final', 'Debajas', 'Precio unit', 'Venta COP',
                     'Observaciones', 'Estado', 'Usuario'])
    for r in datos:
        venta_cop = (r.get('ventas_und', 0) or 0) * (r.get('precio_unit', 0) or 0)
        writer.writerow([
            r['fecha'], r['area'], r['nombre'],
            r['inicio'], r['ingreso'], r['total_dia'],
            r['ventas_und'], r['final'], r['debajas'],
            r.get('precio_unit', 0), venta_cop,
            r.get('observaciones', ''), r.get('estado', ''), r.get('usuario', '')
        ])

    response = make_response(output.getvalue())
    response.headers['Content-Type'] = 'text/csv; charset=utf-8-sig'
    fname = f"produccion_{fecha_ini}_{fecha_fin}.csv"
    response.headers['Content-Disposition'] = f'attachment; filename="{fname}"'
    return response


@app.route('/exportar/produccion/xlsx')
@require_export_auth
def exportar_produccion_xlsx():
    try:
        import openpyxl
        from openpyxl.styles import Font, PatternFill, Alignment
    except ImportError:
        flash('openpyxl no instalado. Usa exportación CSV.', 'danger')
        return redirect(url_for('reporte_produccion'))

    fecha_ini = request.args.get('fecha_ini', date.today().replace(day=1).isoformat())
    fecha_fin = request.args.get('fecha_fin', str(date.today()))
    area      = request.args.get('area', '')
    datos     = db.get_registros_rango(fecha_ini, fecha_fin, area)

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'Producción'

    header_fill = PatternFill('solid', fgColor='2D4A3E')
    header_font = Font(color='FFFFFF', bold=True)
    headers = ['Fecha', 'Área', 'Producto', 'Inicio', 'Ingreso', 'Total día',
               'Ventas', 'Final', 'Debajas', 'Precio unit', 'Venta COP',
               'Observaciones', 'Estado', 'Usuario']
    ws.append(headers)
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center')

    for r in datos:
        venta_cop = (r.get('ventas_und', 0) or 0) * (r.get('precio_unit', 0) or 0)
        ws.append([
            r['fecha'], r['area'], r['nombre'],
            r['inicio'], r['ingreso'], r['total_dia'],
            r['ventas_und'], r['final'], r['debajas'],
            r.get('precio_unit', 0), venta_cop,
            r.get('observaciones', ''), r.get('estado', ''), r.get('usuario', '')
        ])

    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = max(
            len(str(col[0].value or '')), 10)

    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    fname = f"produccion_{fecha_ini}_{fecha_fin}.xlsx"
    response = make_response(output.read())
    response.headers['Content-Type'] = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    response.headers['Content-Disposition'] = f'attachment; filename="{fname}"'
    return response


@app.route('/exportar/energia/json')
@require_export_auth
def exportar_energia_json():
    """Exporta memoria de datos para análisis por agente IA."""
    fecha_ini = request.args.get('fecha_ini', date.today().replace(day=1).isoformat())
    fecha_fin = request.args.get('fecha_fin', str(date.today()))

    lectura   = db.get_lecturas_energia(limit=1)
    totales   = db.get_totales_rango(fecha_ini, fecha_fin)
    resumen   = db.get_resumen_rango(fecha_ini, fecha_fin)

    memoria = {
        'metadata': {
            'generado': str(datetime.now()),
            'periodo': {'inicio': fecha_ini, 'fin': fecha_fin},
            'fuente': 'App LGT-EE — La Gran Tolima',
            'proposito': 'Análisis energético y productivo por agente IA'
        },
        'produccion': {
            'total_ingreso': totales.get('total_ingreso', 0),
            'total_ventas':  totales.get('total_ventas', 0),
            'total_debajas': totales.get('total_debajas', 0),
            'tasa_merma_pct': round(
                totales.get('total_debajas', 0) / max(totales.get('total_ingreso', 1), 1) * 100, 2),
            'por_producto': [
                {'producto': d['nombre'], 'area': d['area'],
                 'ingreso': d['ingreso'], 'ventas': d['ventas'],
                 'debajas': d['debajas'], 'dias': d['dias']}
                for d in resumen
            ]
        },
        'energia': {
            'lbe_2024_kwh_mes': LBE_2024,
            'enpi_piloto_kwh_1000und': 41.25,
            'lecturas': [
                {k: v for k, v in l.items()} for l in db.get_lecturas_energia(limit=12)
            ]
        },
        'kpis_contexto': {
            'enpi_referencia': '41.25 kWh/1000 unidades (Nov-Dic 2025)',
            'lbe_electrica': '3,561 kWh/mes (promedio 2024)',
            'objetivo_ahorro': '10% sobre LBE = ahorro ~356 kWh/mes',
            'cobertura_solar_actual': '28.3% (18 paneles LINC-E)'
        }
    }

    response = make_response(json.dumps(memoria, ensure_ascii=False, indent=2))
    response.headers['Content-Type'] = 'application/json; charset=utf-8'
    fname = f"memoria_IA_{fecha_ini}_{fecha_fin}.json"
    response.headers['Content-Disposition'] = f'attachment; filename="{fname}"'
    return response


@app.route('/exportar/cerrar')
def exportar_cerrar():
    session.pop('export_auth', None)
    flash('Sesión de exportación cerrada.', 'success')
    return redirect(url_for('index'))


# ═══════════════════════════════════════════════════════════════════════════════
if __name__ == '__main__':
    import socket
    hostname = socket.gethostname()
    try:
        ip = socket.gethostbyname(hostname)
    except Exception:
        ip = '127.0.0.1'
    print(f"\n{'='*50}")
    print(f"  La Gran Tolima — Sistema EE")
    print(f"  Abre en el celular: http://{ip}:5000")
    print(f"  Local:              http://localhost:5000")
    print(f"{'='*50}\n")
    app.run(host='0.0.0.0', port=5000, debug=False)
