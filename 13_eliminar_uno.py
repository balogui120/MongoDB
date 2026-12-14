from conector import ConectorMongoDB

# 13 - Eliminar un registro de una Colección

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

nombre = input("Introduce el nombre del alumno cuyo registro quieres eliminar (se eliminará solo uno): ")

filtro = {"nombre": nombre}

# Mostramos el documento que se va a eliminar (si existe)
documento = coleccion.find_one(filtro)
print("Filtro usado:", filtro)
print("Documento encontrado para eliminar:", documento)

resultado = coleccion.delete_one(filtro)

print("Documentos eliminados:", resultado.deleted_count)
