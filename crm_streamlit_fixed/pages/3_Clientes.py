import streamlit as st
import pandas as pd
from db import query, execute

st.set_page_config(page_title="Clientes", page_icon="🧑‍🤝‍🧑", layout="wide")
st.title("🧑‍🤝‍🧑 Clientes") 

with st.form("nuevo_cliente"):
    c1, c2 = st.columns(2)
    with c1:
        nombre = st.text_input("Nombre", max_chars=100)
    with c2:
        email = st.text_input("Email", max_chars=200, placeholder="opcional")
    submitted = st.form_submit_button("Agregar cliente")
    if submitted:
        try:
            if not nombre.strip():
                st.warning("El nombre es obligatorio.")
            else:
                execute("insert into clientes(nombre, email) values(:n, :e)", {"n": nombre.strip(), "e": email.strip() or None})
                st.success("Cliente agregado ✅")
        except Exception as e:
            st.error(f"Error agregando cliente: {e}")

st.markdown("---")
st.subheader("Listado de clientes")
try:
    rows = query("select cliente_id, nombre, email from clientes order by cliente_id desc limit 200")
    df = pd.DataFrame(rows) if rows else pd.DataFrame(columns=["cliente_id","nombre","email"]) 
    st.dataframe(df, use_container_width=True)
except Exception as e:
    st.error(f"Error listando clientes: {e}")
