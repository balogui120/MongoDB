import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from conector import ConectorMongoDB
from dotenv import load_dotenv

load_dotenv()

def crear_base_datos():
    # 1. uri = "mongodb+srv://<usuario>:<password>@cluster0.ejemplo.mongodb.net/?retryWrites=true&w=majority"
    uri = 'mongodb+srv://'+os.getenv("USUARIO_MONGODB")+':'+os.getenv("PASSWORD_MONGODB")+'@'+os.getenv("CLUSTER_MONGODB")+'.'+os.getenv("DOMINIO_MONGODB")+'.mongodb.net/?retryWrites=true&w=majority&appName='+os.getenv("CLUSTER_MONGODB")+""
   
    try:
        # 2. Establecer conexión con el servidor
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        
        # Verificar que el servidor responde
        client.admin.command('ping')
        print("Conexión exitosa a MongoDB.")

        # 3. Seleccionar (o definir) la base de datos y la colección
        # Nota: Aún no se crean físicamente en disco
        db = client["stop_bullying_data"]
        coleccion = db["Acoso_escolar"]



        # 5. Comprobar que la base de datos ya aparece listada en el servidor
        bases_disponibles = client.list_database_names()
        if "stop_bullying_data" in bases_disponibles:
            print("Confirmado: La base de datos 'stop_bullying_data' fue creada correctamente.")

    except ConnectionFailure:
        print("Error: No se pudo conectar al servidor de MongoDB. Verifica que el servicio esté ejecutándose.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
    finally:
        # 6. Cerrar la conexión
        if 'client' in locals():
            client.close()

if __name__ == "__main__":
    crear_base_datos()