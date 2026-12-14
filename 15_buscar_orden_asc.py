from conector import ConectorMongoDB

# 15 - Realiza una búsqueda y ordenala de forma ascedente.

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

# Buscamos todos los documentos que tengan el campo 'edad' y los ordenamos ascendentemente
filtro = {"edad": {"$exists": True}}
resultados = list(coleccion.find(filtro).sort("edad", 1))

print("Filtro usado:", filtro)
print("Orden: edad ascendente (1)")
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
