import streamlit as st
import pandas as pd
from db import query, execute

st.set_page_config(page_title="Productos", page_icon="📦", layout="wide")
st.title("📦 Productos") 

with st.form("nuevo_producto"):
    c1, c2 = st.columns([3,1])
    with c1:
        nombre = st.text_input("Nombre", max_chars=120)
    with c2:
        precio = st.number_input("Precio", min_value=0.0, step=10.0, value=0.0, format="%.2f")
    submitted = st.form_submit_button("Agregar producto")
    if submitted:
        try:
            if not nombre.strip():
                st.warning("El nombre es obligatorio.")
            else:
                execute("insert into productos(nombre, precio) values(:n, :p)", {"n": nombre.strip(), "p": float(precio)})
                st.success("Producto agregado ✅")
        except Exception as e:
            st.error(f"Error agregando producto: {e}")

st.markdown("---")
st.subheader("Listado de productos")
try:
    rows = query("select producto_id, nombre, precio from productos order by producto_id desc limit 200")
    df = pd.DataFrame(rows) if rows else pd.DataFrame(columns=["producto_id","nombre","precio"]) 
    st.dataframe(df, use_container_width=True)
except Exception as e:
    st.error(f"Error listando productos: {e}")
