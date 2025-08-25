import streamlit as st
import pandas as pd
from db import query, execute

st.set_page_config(page_title="Ventas", page_icon="🧾", layout="wide")
st.title("🧾 Ventas")

# --- Crear venta
with st.form("nueva_venta"):
    st.subheader("Crear venta")
    c1, c2, c3 = st.columns([2,2,1])
    clientes = query("select cliente_id, nombre from clientes order by 1")
    productos = query("select producto_id, nombre, precio from productos order by 1")
    cliente_opts = {f"{r['cliente_id']} — {r['nombre']}": r['cliente_id'] for r in clientes}
    prod_opts = {f"{r['producto_id']} — {r['nombre']} ($ {r['precio']})": r['producto_id'] for r in productos}

    with c1:
        cliente_id = st.selectbox("Cliente", list(cliente_opts.keys())) if cliente_opts else None
    with c2:
        producto_id = st.selectbox("Producto", list(prod_opts.keys())) if prod_opts else None
    with c3:
        cantidad = st.number_input("Cantidad", min_value=1, step=1, value=1)

    submitted = st.form_submit_button("Registrar venta")
    if submitted:
        if not cliente_opts or not prod_opts:
            st.error("Cargá al menos un cliente y un producto antes de vender." )
        else:
            try:
                execute(
                    "insert into ventas(cliente_id, producto_id, cantidad) values(:c,:p,:q)",
                    {"c": cliente_opts.get(cliente_id), "p": prod_opts.get(producto_id), "q": int(cantidad)}
                )
                st.success("Venta creada ✅")
            except Exception as e:
                st.error(f"Error creando venta: {e}")

st.markdown("---")
st.subheader("Últimas 50 ventas")
try:
    rows = query(        """        select v.venta_id, v.fecha_venta, c.nombre as cliente, p.nombre as producto, v.cantidad, 
               coalesce(p.precio,0) as precio_unit, coalesce(v.cantidad,0)*coalesce(p.precio,0) as total
          from ventas v
          left join clientes c on c.cliente_id = v.cliente_id
          left join productos p on p.producto_id = v.producto_id
         order by v.venta_id desc
         limit 50
        """    )
    if rows:
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No hay ventas aún.")
except Exception as e:
    st.error(f"Error listando ventas: {e}")
