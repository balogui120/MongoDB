from conector import ConectorMongoDB

# 11 - Obtener todos los registros que cumpla una condición u otra

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

# Condición 1: clase es "1º ESO"
# Condición 2: tipo_acoso es "Ciberacoso"
filtro = {"$or": [{"clase": "1º ESO"}, {"tipo_acoso": "Ciberacoso"}]}
resultados = list(coleccion.find(filtro))

print("Filtro usado (clase = '1º ESO' O tipo_acoso = 'Ciberacoso'):", filtro)
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
