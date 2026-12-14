from conector import ConectorMongoDB

# 8 - Obtener todos los registros que no tengan un atributo en concreto dentro de una Colección
# (Debe existir registros que no tengan ese atributo)

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

# Buscamos documentos que NO tienen el campo 'descripcion'
filtro = {"descripcion": {"$exists": False}}
resultados = list(coleccion.find(filtro))

print("Filtro usado:", filtro)
print("Número de documentos encontrados (sin el atributo 'descripcion'):", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
