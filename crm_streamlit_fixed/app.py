import streamlit as st
from db import get_engine, ensure_schema
from utils import add_sidebar_logo
from sqlalchemy import text

st.set_page_config(page_title="CRM Ventas & Cobranzas", page_icon="📱", layout="wide")
add_sidebar_logo()

st.title("📱 Control 360° — Ventas & Cobranzas")
st.caption("Python + Streamlit + PostgreSQL (SQLAlchemy)")

st.markdown("**Estado de conexión**:")
try:
    eng = get_engine()
    ensure_schema()  # crea tablas mínimas si no existen
    with eng.connect() as conn:
        vers = conn.execute(text("select version();")).scalar()
    st.success("Conectado a PostgreSQL")
    with st.expander("Detalles de versión"):
        st.code(vers)
except Exception as e:
    st.error(f"No se pudo conectar a la base. Revisá `DATABASE_URL`. Error: {e}")

st.info("Usá el menú de la izquierda: **Ventas**, **Cobranzas**, **Clientes**.")
