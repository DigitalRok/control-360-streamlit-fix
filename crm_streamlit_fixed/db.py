import os
from urllib.parse import urlparse, urlunparse, parse_qsl, urlencode
import streamlit as st
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

def _normalize_db_url(url: str) -> str:
    if not url:
        return url
    # Aseguramos driver psycopg2
    if url.startswith("postgresql://"):
        url = "postgresql+psycopg2://" + url.split("://",1)[1]
    # Normalizamos parámetros SSL
    parsed = urlparse(url)
    q = dict(parse_qsl(parsed.query))
    if "ssl" in q:  # reemplazar legacy ?ssl=true
        q.pop("ssl", None)
        q["sslmode"] = "require"
    host = (parsed.hostname or "").lower()
    if host not in ("", "localhost", "127.0.0.1") and "sslmode" not in q:
        q["sslmode"] = "require"
    parsed = parsed._replace(query=urlencode(q))
    return urlunparse(parsed)

_engine: Engine | None = None

def get_engine() -> Engine:
    global _engine
    if _engine is None:
        url = os.getenv("DATABASE_URL") or st.secrets.get("DATABASE_URL", "")
        url = _normalize_db_url(url)
        if not url:
            raise RuntimeError("DATABASE_URL no configurada.")
        _engine = create_engine(url, pool_pre_ping=True)
    return _engine

def query(sql: str, params: dict | None = None):
    eng = get_engine()
    with eng.connect() as conn:
        res = conn.execute(text(sql), params or {})
        try:
            return res.mappings().all()
        except Exception:
            return []

def execute(sql: str, params: dict | None = None):
    eng = get_engine()
    with eng.begin() as conn:
        res = conn.execute(text(sql), params or {})
        try:
            return res.rowcount
        except Exception:
            return 0

def ensure_schema():
    ddl = [
        """create table if not exists clientes(
            cliente_id serial primary key,
            nombre text not null,
            email text
        )""",
        """create table if not exists productos(
            producto_id serial primary key,
            nombre text not null,
            precio numeric(12,2) not null default 0
        )""",
        """create table if not exists ventas(
            venta_id serial primary key,
            fecha_venta date not null default current_date,
            cliente_id int references clientes(cliente_id),
            producto_id int references productos(producto_id),
            cantidad int not null default 1,
            total numeric(12,2) generated always as (cantidad * coalesce((select precio from productos p where p.producto_id = ventas.producto_id), 0)) stored
        )"""
    ]
    eng = get_engine()
    with eng.begin() as conn:
        for stmt in ddl:
            conn.execute(text(stmt))
