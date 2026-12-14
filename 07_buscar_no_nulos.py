from conector import ConectorMongoDB

# 7 - Obtener todos los registros que no tengan valores nulos en un atributo dentro de una Colección
# (Debe existir atributos con valor a nulo)

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

# Buscamos documentos donde 'tipo_acoso' existe y NO es nulo
filtro = {"tipo_acoso": {"$ne": None}}
resultados = list(coleccion.find(filtro))

print("Filtro usado:", filtro)
print("Número de documentos encontrados (tipo_acoso no nulo):", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
