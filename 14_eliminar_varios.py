from conector import ConectorMongoDB

# 14 - Eliminar varios registros de una Colección

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

clase = input("Introduce la clase cuyos registros quieres eliminar (se eliminarán todos los que coincidan): ")

filtro = {"clase": clase}

# Mostramos los documentos que se van a eliminar
documentos = list(coleccion.find(filtro))
print("Filtro usado:", filtro)
print("Número de documentos encontrados para eliminar:", len(documentos))
print("Documentos que se eliminarán:")
for doc in documentos:
    print(doc)

resultado = coleccion.delete_many(filtro)

print("Documentos eliminados:", resultado.deleted_count)
