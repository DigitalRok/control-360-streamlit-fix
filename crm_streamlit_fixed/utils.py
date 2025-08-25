import os
import streamlit as st

def add_sidebar_logo():
    """Muestra logo si existe; si falla o no está, usa un fallback seguro."""
    st.sidebar.markdown("---")
    path = "assets/logo_control360T.png"
    if os.path.exists(path):
        try:
            st.sidebar.image(path, use_container_width=True)
            return
        except Exception:
            pass
    st.sidebar.markdown("**Control 360°**")  # fallback sin riesgo
