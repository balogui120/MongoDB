from conector import ConectorMongoDB

# 17 - Realiza una búsqueda que este limitada por 10 registros.

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

# Buscamos documentos y limitamos el resultado a 10 registros
filtro = {}
resultados = list(coleccion.find(filtro).limit(10))

print("Filtro usado:", filtro)
print("Límite: 10 registros")
print("Número de documentos devueltos:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
