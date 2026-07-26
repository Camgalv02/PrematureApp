import streamlit as st
import joblib
import numpy as np

# Configuración de la página
st.set_page_config(
    page_title="PrematurApp - Estimador de Riesgo Neonatal",
    page_icon="👣",
    layout="wide",
)

# ---------- Modelo ----------
modelo = joblib.load("modelo_riesgo_neonatal.pkl")
escalador = joblib.load("escalador.pkl")

# (Dummy model para que la app corra mientras pruebas la interfaz)
class DummyModel:
    def predict_proba(self, x): return np.array([[0.8, 0.2]])
class DummyScaler:
    def transform(self, x): return x
modelo = DummyModel()
escalador = DummyScaler()

# ---------- Estilos (Forzados con CSS) ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700;800&family=Nunito:wght@400;600;700&display=swap');

:root {
    --nn-bg: #F8FAFC;
    --nn-card: #FFFFFF;
    --nn-primary-dark: #5E35B1; /* Lila oscuro para textos de título que resalten */
    --nn-text: #111111; /* Negro para textos */
    --nn-muted: #555555; /* Gris oscuro para subtítulos */
    
    /* Colores de riesgo (Celeste, Amarillo, Rosa pastel) */
    --nn-low-bg: #E1F5FE;  --nn-low: #039BE5;   /* Celeste */
    --nn-mid-bg: #FFF9C4;  --nn-mid: #FBC02D;   /* Amarillo */
    --nn-high-bg: #FCE4EC; --nn-high: #EC407A;  /* Rosa */
}

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}

/* Forzar colores de texto a negro para evitar problemas con el modo oscuro */
.stApp p, .stApp label, .stApp span, .stApp div[data-testid="stMarkdownContainer"] p {
    color: var(--nn-text) !important;
}
.stApp .nn-section-sub {
    color: var(--nn-muted) !important;
}

/* ------------------------------------------------------------- */
/* ---------- FORZANDO ESTILOS ESPECÍFICOS ---------- */

/* 1. SLIDERS: CAMBIAR ROJO POR LILA PASTEL (#B39DDB) */
/* El botón circular que se arrastra */
div[data-testid="stSlider"] [data-testid="stThumb"] {
    background-color: #B39DDB !important;
    border: 2px solid #B39DDB !important;
}
/* La línea coloreada del progreso del slider */
div[data-testid="stSlider"] [data-testid="stTrack"] div:first-child {
    background-color: #B39DDB !important;
}

/* 2. FORZAR CAJAS DE INPUT A FONDO BLANCO Y TEXTO NEGRO */
/* Esto arregla los inputs numéricos oscuros */
div[data-baseweb="input"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D1D5DB !important;
    color: #111111 !important;
}
div[data-baseweb="input"] input {
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important; /* Para navegadores basados en WebKit/Safari */
}
/* Asegurar que las etiquetas y subtextos cerca de los inputs sean negros */
div[data-testid="stVerticalBlock"] > div > label, 
div[data-testid="stVerticalBlock"] > div > p {
    color: var(--nn-text) !important;
}

/* 3. BOTÓN PRINCIPAL: LILA OSCURO (#5E35B1) CON TEXTO BLANCO */
/* Forma y fondo del botón primario */
button[kind="primary"] {
    border-radius: 14px !important;
    padding: .7rem 1rem !important;
    background-color: var(--nn-primary-dark) !important;
    border: none !important;
}
button[kind="primary"]:hover {
    background-color: #4527A0 !important;
}
/* Forzar que CUALQUIER texto adentro del botón primario sea blanco */
button[kind="primary"] p,
button[kind="primary"] span,
button[kind="primary"] div,
div[data-testid="stButton"] button[kind="primary"] p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-family: 'Baloo 2', sans-serif !important;
    font-weight: 700 !important;
}

/* 4. RADIO BUTTONS LEGIBLES (Texto Negro) */
div[data-baseweb="radio"] label {
    color: var(--nn-text) !important;
}
div[data-baseweb="radio"] input:checked + div {
    background-color: var(--nn-primary-dark) !important;
    border-color: var(--nn-primary-dark) !important;
}
/* ------------------------------------------------------------- */

.stApp { background: var(--nn-bg); }

h1, h2, h3 {
    font-family: 'Baloo 2', sans-serif !important;
    color: var(--nn-primary-dark) !important;
}

/* Subtítulos de sección */
.nn-section-sub {
    font-size: .85rem;
    margin-bottom: 1rem;
}

/* Banner superior con gradiente pastel */
.nn-header {
    background: linear-gradient(120deg, #E1F5FE 0%, #EDE7F6 35%, #FCE4EC 70%, #FFF9C4 100%);
    border-radius: 24px;
    padding: 2rem 2.2rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 6px 18px rgba(94, 53, 177, 0.08);
}
.nn-header h1 {
    font-size: 2.3rem;
    margin: 0 0 .3rem 0;
}
.nn-header p {
    color: var(--nn-muted);
    font-size: 1.05rem;
    margin: 0;
}

/* Títulos de sección en las tarjetas */
.nn-section-title {
    font-family: 'Baloo 2', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--nn-primary-dark);
    margin-bottom: .1rem;
}

/* Tarjetas (containers con border=True) */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 18px !important;
    border: 1px solid #E2E8F0 !important;
    background: var(--nn-card) !important;
    box-shadow: 0 2px 10px rgba(0,0,0,0.02);
}

/* Separador de huellitas */
.nn-divider {
    text-align: center;
    letter-spacing: 1.3rem;
    color: #D1C4E9; /* Lila suave */
    margin: 1.6rem 0;
    font-size: 1.1rem;
}

/* Tarjeta de resultado */
.nn-resultado {
    border-radius: 20px;
    padding: 1.6rem 1.8rem;
    display: flex;
    align-items: center;
    gap: 1.4rem;
    box-shadow: 0 6px 16px rgba(0,0,0,0.06);
}
.nn-resultado .icono { font-size: 2.6rem; line-height: 1; }
.nn-resultado .nivel { font-family: 'Baloo 2', sans-serif; font-weight: 700; font-size: 1.15rem; }
.nn-resultado .pct   { font-family: 'Baloo 2', sans-serif; font-weight: 800; font-size: 2.4rem; line-height: 1.2; }
.nn-resultado .msg   { font-size: .92rem; margin-top: .2rem; } 

footer, #MainMenu { visibility: hidden; }

/* ---- Mobile ---- */
@media (max-width: 768px) {
    [data-testid="column"] { width: 100% !important; flex: 1 1 100% !important; }
    .nn-header { padding: 1.4rem 1.3rem; border-radius: 18px; }
    .nn-header h1 { font-size: 1.6rem; }
    .nn-resultado { flex-direction: column; text-align: center; }
}
</style>
""", unsafe_allow_html=True)


def divisor():
    st.markdown('<div class="nn-divider">👣 👣 👣</div>', unsafe_allow_html=True)


# ---------- Encabezado ----------
st.markdown("""
<div class="nn-header">
    <h1>🩺 PrematurApp - Estimador de Riesgo Neonatal</h1>
    <p>Herramienta de apoyo clínico integral — no reemplaza el criterio médico profesional.</p>
</div>
""", unsafe_allow_html=True)

# ---------- Formulario ----------
col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.markdown('<div class="nn-section-title">👣 Datos perinatales</div>', unsafe_allow_html=True)
        st.markdown('<div class="nn-section-sub">Información registrada al nacer</div>', unsafe_allow_html=True)

        semanas_gestacionales = st.slider("🗓️ Semanas gestacionales", 22, 42, 32)
        peso_al_nacer = st.number_input("⚖️ Peso al nacer (gramos)", min_value=300, max_value=5000, value=1800, step=10)
        apgar_1min = st.slider("💓 APGAR al 1er minuto", 0, 10, 7)
        apgar_5min = st.slider("💓 APGAR al 5to minuto", 0, 10, 8)

with col2:
    with st.container(border=True):
        st.markdown('<div class="nn-section-title">📋 Datos maternos y obstétricos</div>', unsafe_allow_html=True)
        st.markdown('<div class="nn-section-sub">Contexto del embarazo y el parto</div>', unsafe_allow_html=True)

        tipo_parto = st.radio(
            "🏥 Tipo de parto", options=[1, 2],
            format_func=lambda x: "Vaginal" if x == 1 else "Cesárea",
            horizontal=True,
        )
        malformacion_congenita = st.radio(
            "🧬 Malformación congénita", options=[1, 2],
            format_func=lambda x: "Sí" if x == 1 else "No",
            horizontal=True, index=1,  # arranca en "No"
        )
        consultas_prenatales = st.number_input("🍼 Cantidad de consultas prenatales", min_value=0, max_value=20, value=6)
        edad_materna = st.number_input("🎂 Edad materna", min_value=10, max_value=55, value=28)

divisor()

calcular = st.button("Calcular riesgo", type="primary", use_container_width=True)

if calcular:
    datos = np.array([[semanas_gestacionales, peso_al_nacer, apgar_1min, apgar_5min,
                        tipo_parto, malformacion_congenita, consultas_prenatales, edad_materna]])
    
    datos_escalados = escalador.transform(datos)
    probabilidad = modelo.predict_proba(datos_escalados)[0][1]
    pct = probabilidad * 100

    if probabilidad < 0.05:
        nivel, icono, bg, color = "Riesgo bajo", "✅", "var(--nn-low-bg)", "var(--nn-low)"
        mensaje = "Los indicadores están dentro de rangos esperados."
    elif probabilidad < 0.20:
        nivel, icono, bg, color = "Riesgo moderado", "⚠️", "var(--nn-mid-bg)", "var(--nn-mid)"
        mensaje = "Se recomienda un seguimiento más cercano."
    else:
        nivel, icono, bg, color = "Riesgo alto", "🚨", "var(--nn-high-bg)", "var(--nn-high)"
        mensaje = "Se sugiere evaluación clínica prioritaria."

    st.markdown(f"""
    <div class="nn-resultado" style="background:{bg}; border-left:8px solid {color};">
        <div class="icono">{icono}</div>
        <div>
            <div class="nivel" style="color:{color};">{nivel}</div>
            <div class="pct" style="color:{color};">{pct:.1f}%</div>
            <div class="msg" style="color:var(--nn-text);">{mensaje}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.progress(min(probabilidad, 1.0))

st.caption("Proyecto de tesis — CCC. Licenciatura en Ciencia de datos. Modelo predictivo con fines académicos y de apoyo a la decisión clínica.")