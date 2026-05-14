import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# EAFIT Parking - Prototipo navegable
# Para ejecutar:
#   pip install streamlit pandas plotly
#   streamlit run app.py
# ============================================================

st.set_page_config(page_title="EAFIT Parking", page_icon="🚗", layout="wide")

# -----------------------------
# DATOS BASE DEL PROTOTIPO
# -----------------------------
CAPACIDAD_CARROS = 931
CAPACIDAD_MOTOS = 440
CAPACIDAD_TOTAL = CAPACIDAD_CARROS + CAPACIDAD_MOTOS

TARIFA_CARRO = 8700
TARIFA_MOTO = 4300
TARIFA_SITVA = 3820

DIAS_MES = 24  # lunes a sábado durante 4 semanas
VIAJES_SITVA_DIA = 2

HORA_PICO = "6:00 a.m."
HORA_VALLE = "Después de las 7:00 p.m."
HORARIO_PARQUEADERO = "5:00 a.m. a 10:00 p.m."

OCUPACION_PICO = 109
OCUPACION_OPERATIVA = min(OCUPACION_PICO, 100)
SOBREDEMANDA = max(OCUPACION_PICO - 100, 0)
DEMANDA_ESTIMADA = round(CAPACIDAD_TOTAL * (OCUPACION_PICO / 100))
EXCESO_VEHICULOS = max(DEMANDA_ESTIMADA - CAPACIDAD_TOTAL, 0)

GASTO_MENSUAL_CARRO = TARIFA_CARRO * DIAS_MES
GASTO_MENSUAL_MOTO = TARIFA_MOTO * DIAS_MES
GASTO_MENSUAL_SITVA = TARIFA_SITVA * VIAJES_SITVA_DIA * DIAS_MES

# -----------------------------
# OCUPACIÓN GENERAL POR HORA
# -----------------------------
ocupacion_horas = pd.DataFrame({
    "Hora": [
        "5:00 a.m.", "6:00 a.m.", "7:00 a.m.", "8:00 a.m.", "9:00 a.m.",
        "10:00 a.m.", "11:00 a.m.", "12:00 p.m.", "1:00 p.m.", "2:00 p.m.",
        "3:00 p.m.", "4:00 p.m.", "5:00 p.m.", "6:00 p.m.", "7:00 p.m.",
        "8:00 p.m.", "9:00 p.m.", "10:00 p.m."
    ],
    "Ocupación (%)": [
        72, 109, 98, 92, 86,
        78, 70, 66, 63, 58,
        52, 48, 43, 38, 30,
        24, 18, 10
    ]
})

# -----------------------------
# OCUPACIÓN POR PARQUEADERO
# -----------------------------
# Estos valores son de prototipo. Cada parqueadero tiene comportamiento diferente.
# A las 6:00 a.m. todos están al 100%.
ocupacion_parqueaderos = pd.DataFrame({
    "Hora": [
        "5:00 a.m.", "6:00 a.m.", "7:00 a.m.", "8:00 a.m.", "9:00 a.m.",
        "10:00 a.m.", "11:00 a.m.", "12:00 p.m.", "1:00 p.m.", "2:00 p.m.",
        "3:00 p.m.", "4:00 p.m.", "5:00 p.m.", "6:00 p.m.", "7:00 p.m.",
        "8:00 p.m.", "9:00 p.m.", "10:00 p.m."
    ],
    "Guayabos": [
        84, 100, 98, 94, 88,
        81, 75, 70, 66, 61,
        55, 50, 44, 38, 31,
        24, 17, 9
    ],
    "Sur": [
        79, 100, 96, 91, 85,
        78, 72, 66, 60, 55,
        49, 43, 37, 32, 26,
        20, 14, 8
    ],
    "Profesores": [
        68, 100, 93, 89, 83,
        77, 71, 65, 59, 54,
        48, 42, 36, 30, 25,
        19, 13, 7
    ],
    "Idiomas": [
        63, 100, 90, 85, 79,
        73, 67, 61, 55, 50,
        44, 39, 34, 29, 23,
        18, 12, 6
    ],
    "Motos": [
        86, 100, 99, 95, 90,
        84, 78, 73, 68, 63,
        57, 52, 46, 40, 34,
        28, 20, 12
    ]
})

# -----------------------------
# CAPACIDAD POR PARQUEADERO
# -----------------------------
capacidad_df = pd.DataFrame({
    "Parqueadero": [
        "Guayabos",
        "Sur",
        "Profesores",
        "Idiomas",
        "Motos"
    ],
    "Tipo": [
        "Carro",
        "Carro",
        "Carro",
        "Carro",
        "Moto"
    ],
    "Capacidad": [
        249,
        178,
        78,
        426,
        440
    ]
})

historial = pd.DataFrame({
    "Fecha": ["06/05/2026", "07/05/2026", "08/05/2026", "09/05/2026", "11/05/2026", "12/05/2026"],
    "Ingreso": ["5:55 a.m.", "6:10 a.m.", "7:20 a.m.", "6:05 a.m.", "8:30 a.m.", "7:00 p.m."],
    "Salida": ["12:10 p.m.", "1:15 p.m.", "12:40 p.m.", "11:50 a.m.", "2:00 p.m.", "9:20 p.m."],
    "Vehículo": ["Carro", "Carro", "Moto", "Carro", "Moto", "Carro"],
    "Parqueadero": ["Sur", "Guayabos", "Motos", "Profesores", "Motos", "Idiomas"],
    "Tarifa": [8700, 8700, 4300, 8700, 4300, 8700],
    "Estado": ["Finalizado", "Finalizado", "Finalizado", "Finalizado", "Finalizado", "Finalizado"]
})

st.markdown("""
<style>
    .main { background-color: #f7faf8; }
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
    .top-title { font-size: 2.3rem; font-weight: 800; color: #113d2c; margin-bottom: 0.2rem; }
    .subtitle { font-size: 1rem; color: #56645e; margin-bottom: 1.2rem; }
    .metric-card { background: white; border-radius: 18px; padding: 22px; border: 1px solid #e7eee9; box-shadow: 0 4px 16px rgba(20, 60, 40, 0.06); min-height: 130px; }
    .metric-label { font-size: 0.9rem; color: #607169; margin-bottom: 8px; }
    .metric-value { font-size: 2rem; font-weight: 800; color: #0b6b43; }
    .metric-warning { font-size: 2rem; font-weight: 800; color: #c0392b; }
    .small-text { color: #6c7a74; font-size: 0.9rem; }
    .info-box { background: #eaf7ef; border: 1px solid #cdebd8; border-radius: 18px; padding: 18px 22px; color: #16462f; margin-top: 12px; }
    .danger-box { background: #fff0ed; border: 1px solid #ffd1c7; border-radius: 18px; padding: 18px 22px; color: #7a2519; margin-top: 12px; }
    .warning-box { background: #fff8e5; border: 1px solid #ffe08a; border-radius: 18px; padding: 18px 22px; color: #6b4b00; margin-top: 12px; }
    .section-card { background: white; border-radius: 18px; padding: 24px; border: 1px solid #e7eee9; box-shadow: 0 4px 16px rgba(20, 60, 40, 0.05); margin-bottom: 18px; }
    .pill { display: inline-block; padding: 6px 12px; background: #eaf7ef; color: #0b6b43; border-radius: 999px; font-weight: 700; font-size: 0.85rem; margin-right: 8px; margin-bottom: 8px; }
    .pill-red { display: inline-block; padding: 6px 12px; background: #fff0ed; color: #c0392b; border-radius: 999px; font-weight: 700; font-size: 0.85rem; margin-right: 8px; margin-bottom: 8px; }
    .footer-box { margin-top: 25px; padding: 18px; border-radius: 18px; background: #123c2b; color: white; text-align: center; }
    div[data-testid="stSidebar"] { background: #123c2b; }
    div[data-testid="stSidebar"] * { color: white; }
    .sidebar-title { font-size: 1.55rem; font-weight: 800; color: white; margin-bottom: 4px; }
    .sidebar-subtitle { font-size: 0.9rem; color: #cdebd8; margin-bottom: 20px; }
</style>
""", unsafe_allow_html=True)


def money(value):
    return "${:,.0f}".format(value).replace(",", ".")


def page_header(title, subtitle):
    st.markdown(f"<div class='top-title'>{title}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='subtitle'>{subtitle}</div>", unsafe_allow_html=True)


def metric_card(label, value, note="", warning=False):
    value_class = "metric-warning" if warning else "metric-value"
    st.markdown(
        f"""
        <div class='metric-card'>
            <div class='metric-label'>{label}</div>
            <div class='{value_class}'>{value}</div>
            <div class='small-text'>{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def datos_hora_seleccionada(hora):
    ocupacion_general = int(ocupacion_horas.loc[ocupacion_horas["Hora"] == hora, "Ocupación (%)"].iloc[0])

    ocupacion_zonas = ocupacion_parqueaderos[ocupacion_parqueaderos["Hora"] == hora].melt(
        id_vars="Hora",
        var_name="Parqueadero",
        value_name="Ocupación (%)"
    )

    resumen = ocupacion_zonas.merge(capacidad_df, on="Parqueadero", how="left")
    resumen["Cupos ocupados"] = (resumen["Capacidad"] * resumen["Ocupación (%)"] / 100).round().astype(int)
    resumen["Cupos disponibles"] = (resumen["Capacidad"] - resumen["Cupos ocupados"]).clip(lower=0).astype(int)
    resumen["Estado"] = resumen["Ocupación (%)"].apply(
        lambda x: "Disponible" if x < 85 else ("Alta ocupación" if x < 100 else "Lleno")
    )

    cupos_disponibles_total = int(resumen["Cupos disponibles"].sum())
    parqueaderos_disponibles = resumen[resumen["Cupos disponibles"] > 0].copy()
    parqueaderos_llenos = resumen[resumen["Cupos disponibles"] == 0].copy()

    ocupacion_operativa = min(ocupacion_general, 100)
    sobredemanda = max(ocupacion_general - 100, 0)
    demanda_estimada = round(CAPACIDAD_TOTAL * (ocupacion_general / 100))
    exceso_vehiculos = max(demanda_estimada - CAPACIDAD_TOTAL, 0)

    return {
        "ocupacion_general": ocupacion_general,
        "ocupacion_operativa": ocupacion_operativa,
        "sobredemanda": sobredemanda,
        "demanda_estimada": demanda_estimada,
        "exceso_vehiculos": exceso_vehiculos,
        "cupos_disponibles_total": cupos_disponibles_total,
        "resumen": resumen,
        "parqueaderos_disponibles": parqueaderos_disponibles,
        "parqueaderos_llenos": parqueaderos_llenos
    }


with st.sidebar:
    st.markdown("<div class='sidebar-title'>🚗 EAFIT Parking</div>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-subtitle'>Prototipo de gestión inteligente del parqueadero</div>", unsafe_allow_html=True)
    pagina = st.radio(
        "Navegación",
        ["Inicio", "Tarifas", "Historial", "Comparativa SITVA", "Datos del sistema"]
    )
    st.markdown("---")
    st.markdown("**Datos clave**")
    st.write(f"Capacidad total: **{CAPACIDAD_TOTAL} cupos**")
    st.write(f"Hora pico: **{HORA_PICO}**")
    st.write(f"Hora valle: **{HORA_VALLE}**")
    st.write(f"Horario: **{HORARIO_PARQUEADERO}**")


if pagina == "Inicio":
    page_header("Estado del parqueadero en tiempo real", "Mueve la barra horaria para consultar ocupación, sobredemanda y disponibilidad por parqueadero.")

    # ============================================================
    # BARRA HORARIA INTERACTIVA
    # ============================================================
    st.markdown("### Selecciona la hora de consulta")
    hora_seleccionada = st.select_slider(
        "Mueve la barra entre las 5:00 a.m. y las 10:00 p.m.",
        options=ocupacion_horas["Hora"].tolist(),
        value="6:00 a.m."
    )

    datos = datos_hora_seleccionada(hora_seleccionada)

    st.markdown(
        f"""
        <div class='info-box'>
            <b>Hora seleccionada:</b> {hora_seleccionada} &nbsp; | &nbsp;
            <b>Ocupación general:</b> {datos["ocupacion_general"]}% &nbsp; | &nbsp;
            <b>Cupos disponibles estimados:</b> {datos["cupos_disponibles_total"]}
        </div>
        """,
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Ocupación operativa", f"{datos['ocupacion_operativa']}%", f"Consulta para {hora_seleccionada}.", warning=datos["ocupacion_operativa"] >= 100)
    with c2:
        metric_card("Sobredemanda", f"+{datos['sobredemanda']}%", "Demanda por encima de la capacidad.", warning=datos["sobredemanda"] > 0)
    with c3:
        metric_card("Demanda estimada", f"{datos['demanda_estimada']}", "Vehículos demandando cupo.")
    with c4:
        metric_card("Cupos disponibles", f"{datos['cupos_disponibles_total']}", "Suma de cupos libres por parqueadero.", warning=datos["cupos_disponibles_total"] == 0)

    if datos["ocupacion_general"] > 100:
        st.markdown(f"""
        <div class='danger-box'>
            <b>Alerta crítica:</b> a las <b>{hora_seleccionada}</b> se registra una ocupación general del 
            <b>{datos["ocupacion_general"]}%</b>. Esto indica sobredemanda y aproximadamente 
            <b>{datos["exceso_vehiculos"]} vehículos</b> por encima de la capacidad total.
        </div>
        """, unsafe_allow_html=True)
    elif datos["ocupacion_general"] >= 85:
        st.markdown(f"""
        <div class='warning-box'>
            <b>Alta ocupación:</b> a las <b>{hora_seleccionada}</b> la ocupación general es de 
            <b>{datos["ocupacion_general"]}%</b>. Se recomienda revisar parqueaderos con disponibilidad antes de llegar.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class='info-box'>
            <b>Disponibilidad aceptable:</b> a las <b>{hora_seleccionada}</b> la ocupación general es de 
            <b>{datos["ocupacion_general"]}%</b>. Hay cupos disponibles en algunos parqueaderos.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Parqueaderos disponibles según la hora")
    disponibles = datos["parqueaderos_disponibles"].copy()
    llenos = datos["parqueaderos_llenos"].copy()

    if disponibles.empty:
        st.error(f"A las {hora_seleccionada} no hay parqueaderos disponibles. Todos aparecen llenos.")
    else:
        disponibles_vista = disponibles[[
            "Parqueadero", "Tipo", "Capacidad", "Ocupación (%)", "Cupos disponibles", "Estado"
        ]].sort_values("Cupos disponibles", ascending=False)
        st.dataframe(disponibles_vista, use_container_width=True, hide_index=True)

    col_disp, col_lleno = st.columns(2)
    with col_disp:
        st.markdown("#### Con disponibilidad")
        if disponibles.empty:
            st.markdown("<span class='pill-red'>Ninguno disponible</span>", unsafe_allow_html=True)
        else:
            texto_disponibles = ""
            for _, row in disponibles.sort_values("Cupos disponibles", ascending=False).iterrows():
                texto_disponibles += f"<span class='pill'>{row['Parqueadero']}: {int(row['Cupos disponibles'])} cupos</span>"
            st.markdown(texto_disponibles, unsafe_allow_html=True)

    with col_lleno:
        st.markdown("#### Llenos")
        if llenos.empty:
            st.markdown("<span class='pill'>Ninguno lleno</span>", unsafe_allow_html=True)
        else:
            texto_llenos = ""
            for _, row in llenos.iterrows():
                texto_llenos += f"<span class='pill-red'>{row['Parqueadero']}</span>"
            st.markdown(texto_llenos, unsafe_allow_html=True)

    st.markdown("### Ocupación por parqueadero en la hora seleccionada")
    fig_estado = px.bar(
        datos["resumen"],
        x="Parqueadero",
        y="Ocupación (%)",
        color="Estado",
        text="Ocupación (%)",
        title=f"Estado de ocupación a las {hora_seleccionada}"
    )
    fig_estado.add_hline(y=100, line_dash="dash", annotation_text="Lleno")
    fig_estado.update_layout(
        height=410,
        xaxis_title="Parqueadero",
        yaxis_title="Ocupación (%)",
        plot_bgcolor="white",
        paper_bgcolor="white"
    )
    st.plotly_chart(fig_estado, use_container_width=True)

    st.markdown("### Ocupación general por horas del día")
    fig = px.line(
        ocupacion_horas,
        x="Hora",
        y="Ocupación (%)",
        markers=True,
        title="Curva de ocupación general diaria del parqueadero"
    )
    fig.add_hline(y=100, line_dash="dash", annotation_text="Capacidad máxima")
    fig.update_layout(height=430, xaxis_title="Hora", yaxis_title="Ocupación (%)", plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Ocupación por tipo de parqueadero")
    ocupacion_larga = ocupacion_parqueaderos.melt(
        id_vars="Hora",
        var_name="Parqueadero",
        value_name="Ocupación (%)"
    )
    fig_parqueaderos = px.line(
        ocupacion_larga,
        x="Hora",
        y="Ocupación (%)",
        color="Parqueadero",
        markers=True,
        title="Ocupación horaria por parqueadero"
    )
    fig_parqueaderos.add_hline(y=100, line_dash="dash", annotation_text="Totalmente ocupado")
    fig_parqueaderos.update_layout(height=460, xaxis_title="Hora", yaxis_title="Ocupación (%)", plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig_parqueaderos, use_container_width=True)

    st.markdown(f"### Estado detallado a las {hora_seleccionada}")
    resumen_vista = datos["resumen"][[
        "Parqueadero", "Tipo", "Capacidad", "Ocupación (%)", "Cupos ocupados", "Cupos disponibles", "Estado"
    ]]
    st.dataframe(resumen_vista, use_container_width=True, hide_index=True)

    col_a, col_b = st.columns([1.2, 1])
    with col_a:
        st.markdown("### Capacidad por parqueadero")
        fig2 = px.bar(
            capacidad_df,
            x="Parqueadero",
            y="Capacidad",
            color="Tipo",
            text="Capacidad",
            title="Capacidad disponible por parqueadero"
        )
        fig2.update_layout(height=380, xaxis_title="Parqueadero", yaxis_title="Capacidad", plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig2, use_container_width=True)


elif pagina == "Tarifas":
    page_header("Tarifas del parqueadero", "Consulta de costos base y propuesta de tarifa inteligente según la demanda.")

    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card("Tarifa carro", money(TARIFA_CARRO), "Valor por día de uso.")
    with c2:
        metric_card("Tarifa moto", money(TARIFA_MOTO), "Valor por día de uso.")
    with c3:
        metric_card("Pasaje SITVA", money(TARIFA_SITVA), "Valor por viaje.")

    st.markdown("### Calculadora rápida")
    vehiculo = st.selectbox("Selecciona el tipo de vehículo", ["Carro", "Moto"])
    dias = st.slider("Días de asistencia al mes", 1, 30, DIAS_MES)
    tarifa = TARIFA_CARRO if vehiculo == "Carro" else TARIFA_MOTO
    gasto = tarifa * dias
    st.success(f"El gasto mensual estimado en {vehiculo.lower()} es: **{money(gasto)}**")


elif pagina == "Historial":
    page_header("Historial de parqueo", "Ejemplo de registro mensual para que el usuario conozca su gasto acumulado.")

    gasto_historial = historial["Tarifa"].sum()
    ingresos = len(historial)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Ingresos registrados", ingresos, "Movimientos del mes.")
    with c2:
        metric_card("Gasto acumulado", money(gasto_historial), "Según registros de ejemplo.")
    with c3:
        metric_card("Carros", len(historial[historial["Vehículo"] == "Carro"]), "Ingresos en carro.")
    with c4:
        metric_card("Motos", len(historial[historial["Vehículo"] == "Moto"]), "Ingresos en moto.")

    st.markdown("### Movimientos recientes")
    historial_formateado = historial.copy()
    historial_formateado["Tarifa"] = historial_formateado["Tarifa"].apply(money)
    st.dataframe(historial_formateado, use_container_width=True, hide_index=True)

    st.markdown("### Gasto por tipo de vehículo")
    gasto_tipo = historial.groupby("Vehículo", as_index=False)["Tarifa"].sum()
    fig = px.bar(gasto_tipo, x="Vehículo", y="Tarifa", text="Tarifa")
    fig.update_traces(texttemplate="%{text:$,.0f}", textposition="outside")
    fig.update_layout(height=380, yaxis_title="Gasto acumulado", xaxis_title="Tipo de vehículo", plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)


elif pagina == "Comparativa SITVA":
    page_header("Comparativa de gasto mensual: parqueadero vs. SITVA", "Herramienta para que el usuario compare cuánto gasta según su modo de transporte.")

    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card("Carro al mes", money(GASTO_MENSUAL_CARRO), f"{money(TARIFA_CARRO)} × {DIAS_MES} días")
    with c2:
        metric_card("Moto al mes", money(GASTO_MENSUAL_MOTO), f"{money(TARIFA_MOTO)} × {DIAS_MES} días")
    with c3:
        metric_card("SITVA al mes", money(GASTO_MENSUAL_SITVA), f"{money(TARIFA_SITVA)} × 2 viajes × {DIAS_MES} días")

    comparativa = pd.DataFrame({
        "Modo": ["Carro", "Moto", "SITVA"],
        "Costo mensual": [GASTO_MENSUAL_CARRO, GASTO_MENSUAL_MOTO, GASTO_MENSUAL_SITVA]
    })

    st.markdown("### Comparación visual")
    fig = px.bar(comparativa, x="Modo", y="Costo mensual", text="Costo mensual")
    fig.update_traces(texttemplate="%{text:$,.0f}", textposition="outside")
    fig.update_layout(height=420, yaxis_title="Costo mensual estimado", xaxis_title="Modo de transporte", plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)

    ahorro_carro_vs_sitva = GASTO_MENSUAL_CARRO - GASTO_MENSUAL_SITVA
    ahorro_moto_vs_sitva = GASTO_MENSUAL_MOTO - GASTO_MENSUAL_SITVA

    mensaje_carro = (
        f"Usar SITVA en vez de carro podría ahorrar aproximadamente {money(ahorro_carro_vs_sitva)} al mes."
        if ahorro_carro_vs_sitva > 0
        else f"En este caso, usar carro cuesta aproximadamente {money(abs(ahorro_carro_vs_sitva))} menos que SITVA."
    )
    mensaje_moto = (
        f"Usar SITVA en vez de moto podría ahorrar aproximadamente {money(ahorro_moto_vs_sitva)} al mes."
        if ahorro_moto_vs_sitva > 0
        else f"En este caso, usar moto cuesta aproximadamente {money(abs(ahorro_moto_vs_sitva))} menos que SITVA."
    )

    st.markdown(f"""
    <div class='info-box'>
        <b>Lectura del resultado:</b><br>{mensaje_carro}<br>{mensaje_moto}
    </div>
    """, unsafe_allow_html=True)


elif pagina == "Datos del sistema":
    page_header("Datos del sistema", "Base de datos usada por el prototipo para visualizar ocupación, tarifas y capacidad.")

    st.markdown("### Capacidad por parqueadero")
    st.dataframe(capacidad_df, use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Totales")
        totales = pd.DataFrame({
            "Indicador": [
                "Capacidad carros",
                "Capacidad motos",
                "Capacidad total",
                "Ocupación general a las 6:00 a.m.",
                "Demanda estimada",
                "Exceso estimado"
            ],
            "Valor": [
                CAPACIDAD_CARROS,
                CAPACIDAD_MOTOS,
                CAPACIDAD_TOTAL,
                f"{OCUPACION_PICO}%",
                DEMANDA_ESTIMADA,
                EXCESO_VEHICULOS
            ]
        })
        st.dataframe(totales, use_container_width=True, hide_index=True)

    with col2:
        st.markdown("### Tarifas")
        tarifas_df = pd.DataFrame({
            "Concepto": ["Carro", "Moto", "SITVA"],
            "Valor": [money(TARIFA_CARRO), money(TARIFA_MOTO), money(TARIFA_SITVA)]
        })
        st.dataframe(tarifas_df, use_container_width=True, hide_index=True)

    st.markdown("### Ocupación general horaria")
    st.dataframe(ocupacion_horas, use_container_width=True, hide_index=True)

    st.markdown("### Ocupación horaria por parqueadero")
    st.dataframe(ocupacion_parqueaderos, use_container_width=True, hide_index=True)

