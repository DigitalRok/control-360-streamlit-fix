# Control 360° — Streamlit (FIX)

Este paquete corrige los errores que veías en Streamlit Cloud:
- Elimina dependencias frágiles (imágenes en `assets/`).
- Normaliza la `DATABASE_URL` para evitar `connect() got an unexpected keyword argument 'ssl'`.
- Crea tablas mínimas si no existen (clientes, productos, ventas).
- Todas las páginas tienen *try/except* y mensajes claros (sin loops de errores).

## Deploy en Streamlit Cloud

1. Subí estos archivos a tu repo.
2. En **Settings → Secrets**, agregá:
```
DATABASE_URL = "postgresql+psycopg2://USER:PASS@HOST:PORT/DB?sslmode=require"
```
> **No uses** `?ssl=true`. Siempre `sslmode=require`.

3. **Python version**: 3.11 o 3.12
4. **Main file**: `app.py`
5. **Requirements**: usar `requirements.txt` del proyecto.

### Local
```
cp .env.example .env
# Editá DATABASE_URL en .env
streamlit run app.py
```

