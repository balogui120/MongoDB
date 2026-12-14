from conector import ConectorMongoDB

# Eliminar todos los registros y la base de datos

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

# Obtenemos el nombre de la base de datos asociada a la colección
base_datos = coleccion.database
nombre_bd = base_datos.name

# Mostramos el estado actual antes de eliminar
total_documentos = coleccion.count_documents({})
print(f"Base de datos seleccionada: '{nombre_bd}'")
print(f"Colección seleccionada: '{coleccion.name}'")
print(f"Número total de documentos en la colección: {total_documentos}")

confirmacion = input(f"\n¿Estás seguro de que quieres eliminar TODOS los registros y la base de datos '{nombre_bd}'? (escribe 'SI' para confirmar): ")

if confirmacion == "SI":
    # 1. Eliminar todos los registros de la colección (filtro vacío {})
    resultado = coleccion.delete_many({})
    print("Documentos eliminados:", resultado.deleted_count)

    # 2. Eliminar la base de datos completa
    cliente.drop_database(nombre_bd)
    print(f"Base de datos '{nombre_bd}' eliminada correctamente.")
else:
    print("Operación cancelada. No se ha eliminado ningún dato.")