import streamlit as st
from pymongo import MongoClient

# Conexión MongoDB
client = MongoClient("mongodb://root:example@mongodb:27017/")
db = client["info_db"]
collection = db["clean_data"]

st.set_page_config(page_title="Admin Panel", layout="wide")
st.title("🛠️ Panel Administrativo")

# Agregar nuevo registro
st.subheader("📥 Agregar nuevo registro")

with st.form("add_form"):
    title = st.text_input("Título")
    category = st.text_input("Categoría")
    tags = st.text_input("Etiquetas (separadas por coma)")
    submit = st.form_submit_button("Agregar")
    if submit and title:
        document = {
            "title": title,
            "category": category,
            "tags": [t.strip() for t in tags.split(",") if t.strip()]
        }
        collection.insert_one(document)
        st.success("Registro agregado correctamente.")

# Mostrar registros existentes
st.subheader("📄 Registros existentes")
docs = list(collection.find().sort("_id", -1))
for doc in docs:
    st.markdown(f"**Título:** {doc.get('title', '')}")
    st.markdown(f"**Categoría:** {doc.get('category', '')}")
    st.markdown(f"**Etiquetas:** {', '.join(doc.get('tags', []))}")
    col1, col2 = st.columns([1, 3])
    with col1:
        if st.button("🗑️ Eliminar", key=str(doc["_id"])):
            collection.delete_one({"_id": doc["_id"]})
            st.warning("Registro eliminado.")
            st.experimental_rerun()
    st.markdown("---")
