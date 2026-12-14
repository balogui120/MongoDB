from conector import ConectorMongoDB

# 12 - Obtener todos los registros que no cumplan una condición en concreto

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

# Condición: tipo_acoso NO es "Ciberacoso"
filtro = {"tipo_acoso": {"$ne": "Ciberacoso"}}
resultados = list(coleccion.find(filtro))

print("Filtro usado (tipo_acoso distinto de 'Ciberacoso'):", filtro)
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
