from conector import ConectorMongoDB

# 9 - Obtener todos los registros que tengan un valor que coincida con una lista de valores

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

print("Se buscarán documentos cuya clase esté en la lista: ['1º ESO', '2º ESO', '3º ESO']")
lista_valores = ["1º ESO", "2º ESO", "3º ESO"]

filtro = {"clase": {"$in": lista_valores}}
resultados = list(coleccion.find(filtro))

print("Filtro usado:", filtro)
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
