from conector import ConectorMongoDB

# 6 - Obtener varios registros por un filtro por varios atributos dentro de una Colección

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

clase = input("Introduce la clase a buscar (ej: 2º ESO): ")
tipo = input("Introduce el tipo de acoso a buscar (ej: Ciberacoso): ")

filtro = {"clase": clase, "tipo_acoso": tipo}
resultados = list(coleccion.find(filtro))

print("Filtro usado:", filtro)
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
