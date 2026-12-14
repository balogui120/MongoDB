from conector import ConectorMongoDB

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

miquery = {"Tipo de Acoso": "Intimidación"}
nuevosValores = {
    "$set": {
        "Tipo de Acoso": "Acoso psicológico",
        "Descripción del tipo de acoso": "Humillaciones, manipulación, descalificaciones, amenazas o aislamiento social.",
    }
}

resultado = coleccion.update_many(miquery, nuevosValores)

print("Filtro usado:", miquery)
print("Nuevos valores:", nuevosValores)
print("Documentos coincidentes:", resultado.matched_count)
print("Documentos modificados:", resultado.modified_count)
print("Documentos tras la actualización (Tipo de Acoso = 'Acoso psicológico'):")
for documento in coleccion.find({"Tipo de Acoso": "Acoso psicológico"}):
    print(documento)
