import streamlit as st
import pandas as pd
from db import query

st.set_page_config(page_title="Cobranzas", page_icon="💳", layout="wide")
st.title("💳 Cobranzas") 

st.caption("Resumen simple basado en ventas: total por cliente.")

try:
    rows = query(        """        select c.cliente_id, c.nombre as cliente,
               sum(coalesce(p.precio,0) * coalesce(v.cantidad,0)) as total_facturado,
               count(*) as cant_ventas
          from clientes c
          left join ventas v on v.cliente_id = c.cliente_id
          left join productos p on p.producto_id = v.producto_id
         group by 1,2
         order by 1
        """    )
    df = pd.DataFrame(rows) if rows else pd.DataFrame(columns=["cliente_id","cliente","total_facturado","cant_ventas"])
    st.dataframe(df, use_container_width=True)
    st.success("Vista generada sin depender de tablas externas.")
except Exception as e:
    st.error(f"Error generando resumen: {e}")
