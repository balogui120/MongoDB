from conector import ConectorMongoDB

# 10 - Obtener todos los registros que tengan un atributo numérico y que su valor sea superior al especificado en el filtro

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

valor = int(input("Introduce el valor mínimo de gravedad (se buscarán registros con gravedad superior): "))

filtro = {"gravedad": {"$gt": valor}}
resultados = list(coleccion.find(filtro))

print("Filtro usado:", filtro)
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
