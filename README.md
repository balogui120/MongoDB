# Ejercicio práctico MongoDB

Colección de scripts en Python para practicar operaciones CRUD y consultas con MongoDB (PyMongo) sobre la base de datos `stop_bullying_data` y la colección `Acoso_escolar`.

## Requisitos

- Python 3
- Dependencias: `pip install -r requirements.txt`

## Configuración

1. Crea un entorno virtual (opcional):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Crea tu archivo `.env` a partir de la plantilla (no se sube a git):
   ```bash
   cp .env.example .env
   ```
4. Rellena en `.env` tus credenciales de MongoDB Atlas:
   - `USUARIO_MONGODB`
   - `PASSWORD_MONGODB`
   - `CLUSTER_MONGODB`
   - `DOMINIO_MONGODB`

## Uso

- Comprobar la conexión:
  ```bash
  python conexion.py
  ```
- Crear la base de datos/colección:
  ```bash
  python crearBBDD.py
  ```
- Ejecutar el menú interactivo (recomendado):
  ```bash
  python menu.py
  ```
- O ejecutar un script concreto (00–20), por ejemplo:
  ```bash
  python 00_seed_datos.py
  ```

## Estructura de scripts

- `00_seed_datos.py`: carga datos de prueba (incluye casos para nulos, campos ausentes, arrays y >10 docs).
- `01`–`04`: inserción y actualización (uno/varios).
- `05`–`12`, `15`–`20`: consultas (filtros, `$in`, `$gt`, `$or`, `$ne`, orden, límite, `$regex`, arrays, evaluación).
- `13`–`14`: borrado (uno/varios).
- `eliminarTodo.py`: elimina todos los documentos y la base de datos (pide confirmación).

## Notas

- Ejecuta `00_seed_datos.py` antes de probar las consultas para tener datos de ejemplo.
- `eliminarTodo.py` es destructivo: borra la base de datos `stop_bullying_data` si confirmas con `SI`.
- El archivo `.env` contiene credenciales y está ignorado por git; usa `.env.example` como plantilla.
