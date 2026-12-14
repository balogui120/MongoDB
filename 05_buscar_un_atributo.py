from conector import ConectorMongoDB

# 5 - Obtener varios registros por un filtro de un atributo dentro de una Colección

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

valor = input("Introduce la clase a buscar (ej: 1º ESO): ")

filtro = {"clase": valor}
resultados = list(coleccion.find(filtro))

print("Filtro usado:", filtro)
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
