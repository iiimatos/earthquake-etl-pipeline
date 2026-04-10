# 🌍 Seismic Data Pipeline

Pipeline de datos para la ingestión, transformación y almacenamiento de eventos sísmicos en tiempo real utilizando la API pública de USGS.

---

## 🚀 Descripción

Este proyecto implementa un pipeline ETL que:

- Extrae datos de terremotos desde la API de USGS
- Transforma y normaliza la información
- Almacena los datos en una base de datos relacional usando ORM
- Evita duplicados mediante control de claves primarias
- Permite ejecución automatizada

---

## 🧱 Arquitectura

```
app/
│
├── api_client.py        # Cliente para consumir la API
├── database.py          # Configuración de la base de datos
├── models.py            # Definición de entidades (ORM)
├── main.py              # Orquestador principal
│
├── services/
│   └── earthquake_service.py   # Lógica de transformación y persistencia
│
├── utils/
│   └── logger.py        # Configuración de logging
```

---

## ⚙️ Tecnologías utilizadas

- Python 3
- SQLAlchemy (ORM)
- SQLite (base de datos)
- Requests (consumo de API)
- Logging (monitoreo)

---

## 🔄 Flujo del pipeline

1. **Extract**
   - Se consumen datos desde la API de USGS

2. **Transform**
   - Normalización de estructura
   - Conversión de timestamps
   - Limpieza de datos

3. **Load**
   - Inserción en base de datos
   - Validación de duplicados

---

## 📦 Instalación

### 1. Clonar repositorio

```bash
git clone <repo-url>
cd seismic-data-pipeline
```

### 2. Crear entorno virtual

```bash
python -m venv venv
```

### 3. Activar entorno

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## ▶️ Ejecución

Ejecutar el pipeline:

```bash
py -m app.main
```

---

## 🗄️ Base de datos

El proyecto utiliza SQLite por defecto:

```
earthquakes.db
```

Puedes visualizarla con:

- DB Browser for SQLite
- DBeaver
- CLI (`sqlite3`)

---

## 🔁 Automatización

Este pipeline puede automatizarse usando:

- Cron Jobs (Linux/Mac)
- Task Scheduler (Windows)
- Apache Airflow (nivel avanzado)

---

## 📈 Posibles mejoras

- Migración a PostgreSQL
- Implementación de Apache Airflow
- Manejo de retries y fallos de API
- Tests automatizados (pytest)
- Dockerización
- Data Warehouse (BigQuery / Snowflake)

---

## 🧠 Aprendizajes clave

- Diseño de pipelines ETL
- Separación de responsabilidades
- Uso de ORM en proyectos de datos
- Manejo de datos en tiempo real
- Buenas prácticas de ingeniería

---

## 📌 Autor

Proyecto desarrollado como práctica avanzada de Data Engineering.
