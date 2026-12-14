from conector import ConectorMongoDB

# 18 - Realizar una operación que filtre por una expresión regular.

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

patron = input("Introduce un patrón para buscar en el nombre (ej: ^A, Lu, a$): ")

# Búsqueda por expresión regular en el campo 'nombre' (sin distinguir mayúsculas/minúsculas)
filtro = {"nombre": {"$regex": patron, "$options": "i"}}
resultados = list(coleccion.find(filtro))

print("Filtro usado:", filtro)
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
