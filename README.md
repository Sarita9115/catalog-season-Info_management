# 📚 Sistema Web de Gestión y Consulta de Información

Este proyecto es un sistema web funcional que permite organizar, etiquetar, buscar y visualizar información cargada desde un archivo CSV estructurado. Se basa en una arquitectura distribuida con **Airflow**, **MongoDB**, y **Streamlit**, y fue diseñado para facilitar la consulta y administración de datos de forma accesible y usable.

---

## 🚀 ¿Cómo usar el sistema?

Siga estos pasos:

### 1. 📦 Iniciar Docker por primera vez

Abra una terminal dentro del proyecto y ejecute:

```bash
docker compose up init
```

Este paso prepara el entorno (bases de datos, volumenes, etc.).

### 2. ▶️ Iniciar el sistema normalmente

Una vez terminado el paso anterior, arranque el sistema con:

```bash
docker compose up
```

---

### 3. 🌐 Abrir Airflow en el navegador

Ingrese a: [http://localhost:8080](http://localhost:8080)

Inicie sesión con:

- **Usuario:** `airflow`
- **Contraseña:** `airflow`

Una vez dentro:

- Busque el DAG llamado `etl_mynta_csv_to_mongodb`
- Haga clic en el botón ▶️ (Run) en la columna de la derecha

Esto iniciará la carga y limpieza del archivo CSV automáticamente.

---

### 4. 🧾 Ver el catálogo en Streamlit

Después de ejecutar el DAG con éxito, abra en el navegador:

```
http://localhost:8501
```

Ahí podrá navegar el catálogo con filtros, búsqueda, categorías y etiquetas.

---

## 🛠️ ¿Y si algo no funciona?

A veces, el contenedor de Airflow no tiene permisos para escribir en la carpeta `data`.

Si ve un error tipo `PermissionError` al guardar el archivo limpio:

### 5. 🛡️ Reparar permisos (solo si hay error)

Ejecute este comando en terminal (desde el directorio `project`):

```bash
chmod 777 -R logs
```
```bash
chmod 777 -R data
```

Esto da permisos de lectura/escritura a la carpeta `data` y `logs`.

---

### 6. 🧹 Resetear todo en caso de errores

Si algo falla o no carga correctamente, puede hacer un reinicio limpio:

```bash
docker compose down --remove-orphans
docker compose up init
docker compose up
```

Después de eso, repita los pasos 3 y 4.

---

## 👩‍💻 Tecnologías usadas

- **Apache Airflow**: orquestación de procesos ETL
- **MongoDB**: almacenamiento no relacional
- **Streamlit**: visualización interactiva del catálogo
- **Docker**: contenerización del sistema

---

> Este sistema fue diseñado para ser fácilmente entendible, ejecutable en pocos pasos, y demostrable en cualquier máquina con Docker instalado.