"""
Sistema de Gestión de Eficiencia Energética
Panadería La Gran Tolima — Bogotá
Prototipo v0.1 | ISO 50001:2018
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import date, datetime
import json
import os

# ─────────────────────────────────────────────
# CONFIGURACIÓN GLOBAL
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="EE · La Gran Tolima",
    page_icon="🍞",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)

PROD_FILE    = os.path.join(DATA_DIR, "produccion.csv")
MEDIDOR_FILE = os.path.join(DATA_DIR, "medidor.csv")
MANT_FILE    = os.path.join(DATA_DIR, "mantenimiento.csv")

# ─────────────────────────────────────────────
# CARACTERIZACIÓN ENERGÉTICA (kWh/und)
# Fuente: Caracterización Energética - Productos Panadería v2.docx
# P_moj = 0.75 kW | P_horno = 4.40 kW | Tarifa = $877 COP/kWh
# ─────────────────────────────────────────────
ENERGIA = {
    "Hojaldrado":           0.00429,   # GA-FR-01
    "Calentano":            0.00775,   # GA-FR-10
    "Coco":                 0.01453,   # GA-FR-16
    "Leche":                0.02042,   # GA-FR-15
    "Masa Madre":           0.07266,   # GA-FR-17
    "Queso Pequeño":        0.00850,   # GA-FR-09
    "Bono Pequeño":         0.01444,   # GA-FR-04
    "Bono Grande":          0.12667,   # GA-FR-04
    "Yuca Pequeño":         0.01517,   # GA-FR-03
    "Yuca Grande":          0.12639,   # GA-FR-03
    "Francés Pequeño":      0.07477,   # GA-FR-02
    "Francés Grande":       0.17945,   # GA-FR-02
    "Francés con Queso Grande": 0.17945,
    "Molde Blandito":       0.31285,   # GA-FR-23
    "Roscas de la vega":    0.01457,   # GA-FR-06
    "Rosquitas":            0.00948,   # GA-FR-05
    "Mogolla 7 Granos":     0.18990,   # GA-FR-22 sin molde aprox
    "7 granos Grandre":     0.18990,
    "7 granos Grande Molde":0.31649,
    "Roscon de Arequipe Pequeño":  0.04595,  # GA-FR-14
    "Roscon de Bocadillo Pequeño": 0.04595,
    "Relleno":              0.02757,   # GA-FR-14
    "Pera":                 0.02757,
    "Calao":                0.01088,   # GA-FR-25
    "Torta de Mazorca":     2.93333,   # GA-FR-00 — COP/unidad (≈1 unidad/lote)
    "Achiras":              None,      # sin und definida
    "Pan de Bono":          0.01444,
    "Pan de Bono Grande":   0.12667,
    "Pan de Yuca":          0.01517,
    "Pan de Yuca Grande":   0.12639,
    "Mogolla Campesina":    0.01989,
    "Costeño":              0.01592,
    "Blandito":             0.01326,
    "Chicharrona":          0.04421,
    "Jamon y Queso Personal":0.04421,
    "Sándwich":             0.04421,
    "Hamburguesa":          0.04421,
}

TARIFA_COP = 877  # COP/kWh

# ─────────────────────────────────────────────
# EQUIPOS
# ─────────────────────────────────────────────
EQUIPOS = [
    {"nombre": "Horno Horvipan",       "potencia_kW": 4.40, "marca": "Horvipan",   "adquisicion": "2015-01-01", "vida_util_años": 15},
    {"nombre": "Mojadora / Amasadora", "potencia_kW": 0.75, "marca": "N/D",        "adquisicion": "2015-01-01", "vida_util_años": 10},
    {"nombre": "Exhibidora de pan",    "potencia_kW": 0.40, "marca": "N/D",        "adquisicion": "2018-01-01", "vida_util_años": 10},
    {"nombre": "Vitrina refrigerada",  "potencia_kW": 0.35, "marca": "N/D",        "adquisicion": "2019-01-01", "vida_util_años": 10},
    {"nombre": "Iluminación general",  "potencia_kW": 0.20, "marca": "Varias",     "adquisicion": "2020-01-01", "vida_util_años": 5},
    {"nombre": "Sistema solar FV",     "potencia_kW": 6.30, "marca": "Solvitare",  "adquisicion": "2026-01-01", "vida_util_años": 25},
]

# ─────────────────────────────────────────────
# HELPERS DE PERSISTENCIA
# ─────────────────────────────────────────────
def cargar_csv(path, cols):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return pd.read_csv(path)
    return pd.DataFrame(columns=cols)

def guardar_csv(df, path):
    df.to_csv(path, index=False)

# ─────────────────────────────────────────────
# SIDEBAR — NAVEGACIÓN
# ─────────────────────────────────────────────
st.sidebar.title("La Gran Tolima")
st.sidebar.caption("Sistema de Eficiencia Energética · ISO 50001")
pagina = st.sidebar.radio(
    "Módulo",
    [
        "Dashboard",
        "Registro de Producción",
        "Medidor y Recibos",
        "Análisis Energético",
        "Equipos y Mantenimiento",
        "Monitoreo Solar",
    ],
)
st.sidebar.divider()
st.sidebar.caption("Prototipo v0.1 · Tesis Universidad El Bosque 2025")

# ═══════════════════════════════════════════════════════════════
# 1. DASHBOARD
# ═══════════════════════════════════════════════════════════════
if pagina == "Dashboard":
    st.title("Panel de Control — Eficiencia Energética")
    st.caption(f"Hoy: {date.today().strftime('%d/%m/%Y')}")

    df_prod = cargar_csv(PROD_FILE, ["fecha", "producto", "unidades"])
    df_med  = cargar_csv(MEDIDOR_FILE, ["fecha", "lectura_kwh", "valor_recibo_cop", "periodo"])

    # KPIs
    c1, c2, c3, c4 = st.columns(4)

    total_und = int(df_prod["unidades"].sum()) if not df_prod.empty else 0
    c1.metric("Unidades producidas (total)", f"{total_und:,}")

    # Energía estimada desde producción
    if not df_prod.empty:
        df_e = df_prod.copy()
        df_e["kwh"] = df_e.apply(
            lambda r: (ENERGIA.get(r["producto"]) or 0) * r["unidades"], axis=1
        )
        kwh_est = df_e["kwh"].sum()
    else:
        kwh_est = 0
    c2.metric("kWh estimado (producción)", f"{kwh_est:,.1f} kWh")

    total_cop = int(df_med["valor_recibo_cop"].sum()) if not df_med.empty else 0
    c3.metric("Total pagado en recibos", f"${total_cop:,.0f} COP")

    dias = df_prod["fecha"].nunique() if not df_prod.empty else 0
    c4.metric("Días con registro", dias)

    st.divider()

    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("Producción por mes")
        if not df_prod.empty:
            df_prod["fecha"] = pd.to_datetime(df_prod["fecha"])
            by_month = df_prod.groupby(df_prod["fecha"].dt.to_period("M"))["unidades"].sum().reset_index()
            by_month["fecha"] = by_month["fecha"].astype(str)
            fig, ax = plt.subplots(figsize=(6, 3))
            ax.bar(by_month["fecha"], by_month["unidades"], color="#555555")
            ax.set_xlabel("Mes")
            ax.set_ylabel("Unidades")
            ax.tick_params(axis="x", rotation=30)
            fig.tight_layout()
            st.pyplot(fig)
        else:
            st.info("Sin datos de producción aún.")

    with col_b:
        st.subheader("Consumo real vs estimado (kWh)")
        if not df_med.empty and kwh_est > 0:
            kwh_real = df_med["lectura_kwh"].diff().dropna().sum()
            fig2, ax2 = plt.subplots(figsize=(6, 3))
            ax2.bar(["Estimado\n(fichas)", "Medido\n(recibo)"],
                    [kwh_est, kwh_real], color=["#444444", "#888888"])
            ax2.set_ylabel("kWh")
            fig2.tight_layout()
            st.pyplot(fig2)
        else:
            st.info("Ingresa datos de medidor y producción para ver comparación.")

# ═══════════════════════════════════════════════════════════════
# 2. REGISTRO DE PRODUCCIÓN
# ═══════════════════════════════════════════════════════════════
elif pagina == "Registro de Producción":
    st.title("Registro de Producción Diaria")

    df = cargar_csv(PROD_FILE, ["fecha", "producto", "unidades"])

    with st.form("form_prod"):
        col1, col2, col3 = st.columns([1, 2, 1])
        fecha_sel  = col1.date_input("Fecha", value=date.today())
        producto_sel = col2.selectbox("Producto", sorted(ENERGIA.keys()))
        und_sel    = col3.number_input("Unidades producidas", min_value=0, step=1)
        submitted  = st.form_submit_button("Registrar")

    if submitted and und_sel > 0:
        nueva = pd.DataFrame([{"fecha": str(fecha_sel), "producto": producto_sel, "unidades": und_sel}])
        df = pd.concat([df, nueva], ignore_index=True)
        guardar_csv(df, PROD_FILE)
        st.success(f"Registrado: {und_sel} und de {producto_sel} el {fecha_sel}")

    st.divider()
    st.subheader("Historial")
    if not df.empty:
        df["kWh est."] = df.apply(
            lambda r: round((ENERGIA.get(r["producto"]) or 0) * r["unidades"], 3), axis=1
        )
        df["COP est."] = (df["kWh est."] * TARIFA_COP).round(0).astype(int)
        st.dataframe(df.sort_values("fecha", ascending=False), use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Descargar CSV", csv, "produccion.csv", "text/csv")
    else:
        st.info("Aún no hay registros. Ingresa el primer día de producción.")

# ═══════════════════════════════════════════════════════════════
# 3. MEDIDOR Y RECIBOS
# ═══════════════════════════════════════════════════════════════
elif pagina == "Medidor y Recibos":
    st.title("Lecturas del Medidor y Recibos de Luz")
    st.caption("Registra la lectura del contador y el valor del recibo para cruzar con el consumo estimado.")

    df = cargar_csv(MEDIDOR_FILE, ["fecha", "lectura_kwh", "valor_recibo_cop", "periodo"])

    with st.form("form_med"):
        c1, c2, c3, c4 = st.columns(4)
        fecha_m   = c1.date_input("Fecha lectura", value=date.today())
        lectura   = c2.number_input("Lectura contador (kWh)", min_value=0.0, step=0.1, format="%.1f")
        recibo    = c3.number_input("Valor recibo ($COP)", min_value=0, step=1000)
        periodo   = c4.text_input("Periodo facturado", placeholder="ej. nov-2025")
        sub_med   = st.form_submit_button("Guardar lectura")

    if sub_med:
        nueva = pd.DataFrame([{
            "fecha": str(fecha_m), "lectura_kwh": lectura,
            "valor_recibo_cop": recibo, "periodo": periodo
        }])
        df = pd.concat([df, nueva], ignore_index=True)
        guardar_csv(df, MEDIDOR_FILE)
        st.success("Lectura guardada.")

    st.divider()
    if not df.empty:
        df["lectura_kwh"] = pd.to_numeric(df["lectura_kwh"])
        df = df.sort_values("fecha")
        df["consumo_periodo_kwh"] = df["lectura_kwh"].diff()
        df["tarifa_efectiva_COP/kWh"] = (
            df["valor_recibo_cop"] / df["consumo_periodo_kwh"]
        ).round(1)
        st.dataframe(df, use_container_width=True)

        if len(df) > 1:
            fig, ax = plt.subplots(figsize=(8, 3))
            ax.plot(df["fecha"], df["lectura_kwh"], marker="o", color="#333333")
            ax.set_ylabel("kWh acumulado")
            ax.set_xlabel("Fecha")
            ax.tick_params(axis="x", rotation=30)
            fig.tight_layout()
            st.pyplot(fig)
    else:
        st.info("Sin lecturas aún. Ingresa la primera lectura del contador.")

# ═══════════════════════════════════════════════════════════════
# 4. ANÁLISIS ENERGÉTICO
# ═══════════════════════════════════════════════════════════════
elif pagina == "Análisis Energético":
    st.title("Análisis de Consumo Energético")

    df_prod = cargar_csv(PROD_FILE, ["fecha", "producto", "unidades"])

    if df_prod.empty:
        st.warning("Ingresa datos de producción primero.")
        st.stop()

    df_prod["fecha"] = pd.to_datetime(df_prod["fecha"])
    df_prod["kwh"] = df_prod.apply(
        lambda r: (ENERGIA.get(r["producto"]) or 0) * r["unidades"], axis=1
    )
    df_prod["cop"] = df_prod["kwh"] * TARIFA_COP

    st.subheader("Consumo por producto")
    by_prod = df_prod.groupby("producto")[["kwh", "cop", "unidades"]].sum().sort_values("kwh", ascending=False)
    st.dataframe(by_prod.style.format({"kwh": "{:.2f}", "cop": "${:,.0f}", "unidades": "{:,.0f}"}),
                 use_container_width=True)

    fig, ax = plt.subplots(figsize=(10, 4))
    top10 = by_prod.head(10)
    ax.barh(top10.index[::-1], top10["kwh"][::-1], color="#444444")
    ax.set_xlabel("kWh total estimado")
    ax.set_title("Top 10 productos por consumo energético")
    fig.tight_layout()
    st.pyplot(fig)

    st.divider()
    st.subheader("Consumo mensual estimado")
    by_month = df_prod.groupby(df_prod["fecha"].dt.to_period("M"))[["kwh", "cop"]].sum().reset_index()
    by_month["fecha"] = by_month["fecha"].astype(str)

    fig2, ax2 = plt.subplots(figsize=(10, 3))
    ax2.bar(by_month["fecha"], by_month["kwh"], color="#555555")
    ax2.set_ylabel("kWh estimado")
    ax2.set_xlabel("Mes")
    ax2.tick_params(axis="x", rotation=30)
    fig2.tight_layout()
    st.pyplot(fig2)

    st.subheader("Indicadores energéticos (EnPIs)")
    total_kwh = df_prod["kwh"].sum()
    total_und = df_prod["unidades"].sum()
    enpi_und  = total_kwh / total_und if total_und > 0 else 0
    st.metric("EnPI — kWh por unidad producida (global)", f"{enpi_und:.5f} kWh/und")
    st.metric("Costo energético estimado total", f"${total_kwh * TARIFA_COP:,.0f} COP")

# ═══════════════════════════════════════════════════════════════
# 5. EQUIPOS Y MANTENIMIENTO
# ═══════════════════════════════════════════════════════════════
elif pagina == "Equipos y Mantenimiento":
    st.title("Equipos y Calendario de Mantenimiento")

    tab1, tab2 = st.tabs(["Hoja de vida de equipos", "Calendario de mantenimiento"])

    with tab1:
        st.subheader("Inventario de equipos")
        hoy = date.today()
        filas = []
        for eq in EQUIPOS:
            adq  = datetime.strptime(eq["adquisicion"], "%Y-%m-%d").date()
            años = (hoy - adq).days / 365.25
            vida = eq["vida_util_años"]
            depr = min(años / vida, 1.0) * 100
            filas.append({
                "Equipo":              eq["nombre"],
                "Potencia (kW)":       eq["potencia_kW"],
                "Marca":               eq["marca"],
                "Adquisición":         eq["adquisicion"],
                "Vida útil (años)":    vida,
                "Antigüedad (años)":   round(años, 1),
                "Depreciación (%)":    round(depr, 1),
                "Estado":              "⚠️ Por reemplazar" if depr >= 80 else "✅ Operativo",
            })
        st.dataframe(pd.DataFrame(filas), use_container_width=True)

    with tab2:
        st.subheader("Registro de mantenimiento")
        df_m = cargar_csv(MANT_FILE, ["fecha", "equipo", "tipo", "descripcion", "responsable"])

        with st.form("form_mant"):
            c1, c2, c3 = st.columns([1, 2, 1])
            fecha_mn  = c1.date_input("Fecha", value=date.today(), key="f_mant")
            equipo_mn = c2.selectbox("Equipo", [e["nombre"] for e in EQUIPOS])
            tipo_mn   = c3.selectbox("Tipo", ["Preventivo", "Correctivo", "Predictivo"])
            desc_mn   = st.text_area("Descripción del mantenimiento", height=80)
            resp_mn   = st.text_input("Responsable")
            sub_mn    = st.form_submit_button("Registrar mantenimiento")

        if sub_mn and desc_mn:
            nueva = pd.DataFrame([{
                "fecha": str(fecha_mn), "equipo": equipo_mn,
                "tipo": tipo_mn, "descripcion": desc_mn, "responsable": resp_mn
            }])
            df_m = pd.concat([df_m, nueva], ignore_index=True)
            guardar_csv(df_m, MANT_FILE)
            st.success("Mantenimiento registrado.")

        if not df_m.empty:
            st.dataframe(df_m.sort_values("fecha", ascending=False), use_container_width=True)

# ═══════════════════════════════════════════════════════════════
# 6. MONITOREO SOLAR
# ═══════════════════════════════════════════════════════════════
elif pagina == "Monitoreo Solar":
    st.title("Sistema Solar Fotovoltaico — La Gran Tolima")

    st.info(
        "Empresa instaladora: **Solvitare** · Responsable: Andrés Herrera  \n"
        "Sistema: 18 paneles · On-grid · Inversión: $27M COP  \n"
        "Estado actual: **En etapa de diseño de ingeniería**"
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Paneles instalados", "18")
    c2.metric("Potencia estimada", "~6.3 kWp")
    c3.metric("Modalidad", "Inyección a red")

    st.divider()
    st.subheader("Registro manual de generación solar")
    st.caption(
        "Mientras se integra la app de Solvitare, ingresa manualmente la generación "
        "diaria desde el inversor o la app del fabricante."
    )

    SOLAR_FILE = os.path.join(DATA_DIR, "solar.csv")
    df_sol = cargar_csv(SOLAR_FILE, ["fecha", "kwh_generado", "kwh_consumido_red", "nota"])

    with st.form("form_solar"):
        cs1, cs2, cs3 = st.columns(3)
        fecha_s  = cs1.date_input("Fecha", value=date.today(), key="f_sol")
        gen_s    = cs2.number_input("kWh generados (inversor)", min_value=0.0, step=0.1, format="%.2f")
        cons_red = cs3.number_input("kWh consumidos de la red", min_value=0.0, step=0.1, format="%.2f")
        nota_s   = st.text_input("Nota")
        sub_s    = st.form_submit_button("Guardar")

    if sub_s:
        nueva = pd.DataFrame([{"fecha": str(fecha_s), "kwh_generado": gen_s,
                                "kwh_consumido_red": cons_red, "nota": nota_s}])
        df_sol = pd.concat([df_sol, nueva], ignore_index=True)
        guardar_csv(df_sol, SOLAR_FILE)
        st.success("Registro solar guardado.")

    if not df_sol.empty:
        df_sol["kwh_generado"]      = pd.to_numeric(df_sol["kwh_generado"])
        df_sol["kwh_consumido_red"] = pd.to_numeric(df_sol["kwh_consumido_red"])
        total_gen  = df_sol["kwh_generado"].sum()
        total_red  = df_sol["kwh_consumido_red"].sum()
        ahorro_est = total_gen * TARIFA_COP

        kp1, kp2, kp3 = st.columns(3)
        kp1.metric("Total generado",        f"{total_gen:.1f} kWh")
        kp2.metric("Total consumido de red", f"{total_red:.1f} kWh")
        kp3.metric("Ahorro estimado",        f"${ahorro_est:,.0f} COP")

        fig, ax = plt.subplots(figsize=(10, 3))
        ax.plot(df_sol["fecha"], df_sol["kwh_generado"],      label="Generado solar", color="#333333", marker="o")
        ax.plot(df_sol["fecha"], df_sol["kwh_consumido_red"], label="Consumo red",    color="#999999", marker="s", linestyle="--")
        ax.set_ylabel("kWh")
        ax.legend()
        ax.tick_params(axis="x", rotation=30)
        fig.tight_layout()
        st.pyplot(fig)
    else:
        st.info("Sin registros solares aún.")
