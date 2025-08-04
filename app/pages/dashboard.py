import streamlit as st
import pandas as pd
import ast
from pathlib import Path

# Rutas
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "clean_data.csv"

# Cargar datos con caché para evitar recarga en cada interacción
@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    if "tags" in df.columns:
        df["tags"] = df["tags"].apply(lambda x: ast.literal_eval(x) if pd.notnull(x) else [])
    return df

df = load_data()

# Sidebar de navegación
st.sidebar.header("🔍 Navegación y filtros")
query = st.sidebar.text_input("Buscar por palabra clave")

# Selección de columna categórica
categorical_cols = df.select_dtypes(include='object').columns.tolist()
category_col = st.sidebar.selectbox("Categoría:", categorical_cols if categorical_cols else ["Ninguna"])

# Filtrado por valor de categoría
if category_col != "Ninguna":
    category_vals = df[category_col].dropna().unique().tolist()
    selected_category = st.sidebar.selectbox("Selecciona un valor:", ["Todos"] + category_vals)
else:
    selected_category = "Todos"

# Filtrado por etiquetas
if "tags" in df.columns:
    all_tags = sorted(set(tag for sublist in df["tags"] for tag in sublist))
    selected_tags = st.sidebar.multiselect("Filtrar por etiquetas:", all_tags)
else:
    selected_tags = []

# Filtro principal
filtered_df = df.copy()

if selected_category != "Todos":
    filtered_df = filtered_df[filtered_df[category_col] == selected_category]

if query:
    filtered_df = filtered_df[
        filtered_df.apply(lambda row: query.lower() in str(row.values).lower(), axis=1)
    ]

if selected_tags:
    filtered_df = filtered_df[filtered_df["tags"].apply(lambda tags: all(tag in tags for tag in selected_tags))]

# Modo de vista
st.sidebar.markdown("---")
view_mode = st.sidebar.radio("🔀 Modo de vista:", ["Catálogo", "Tabla"])

# Límite de ítems mostrados
max_items = st.sidebar.slider("Cuántos ítems mostrar:", 10, 500, 50)
filtered_df = filtered_df.head(max_items)

# Vista principal
st.title("📦 Catálogo de Información")

if filtered_df.empty:
    st.warning("No se encontraron resultados con los filtros aplicados.")
elif view_mode == "Tabla":
    st.dataframe(filtered_df)
else:
    for _, row in filtered_df.iterrows():
        with st.container():
            st.markdown("### 🔹 " + str(row.get("title") or row.get("name") or "Sin título"))
            for col in ["description", "summary", "category"]:
                if col in row:
                    st.markdown(f"**{col.capitalize()}:** {row[col]}")
            if "tags" in row and isinstance(row["tags"], list):
                st.markdown("🏷️ " + ", ".join(row["tags"]))
            st.markdown("---")

# Evaluación de usabilidad
st.sidebar.markdown("---")
st.sidebar.subheader("📝 Feedback de Usabilidad")
rating = st.sidebar.slider("¿Qué tan fácil fue usar este sistema?", 1, 5)
comentario = st.sidebar.text_area("Comentario:")
if st.sidebar.button("Enviar"):
    st.success("¡Gracias por tu evaluación!")
