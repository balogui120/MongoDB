from conector import ConectorMongoDB

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

miquery = {"clase": "1º ESO"}
nuevosValores = {"$set": {"clase": "2º ESO"}}

resultado = coleccion.update_one(miquery, nuevosValores)

print("Filtro usado:", miquery)
print("Nuevos valores:", nuevosValores)
print("Documentos coincidentes:", resultado.matched_count)
print("Documentos modificados:", resultado.modified_count)
print("Documentos tras la actualización (clase = '2º ESO'):")
for clase in coleccion.find({"clase": "2º ESO"}):
    print(clase)
