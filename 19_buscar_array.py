from conector import ConectorMongoDB

# 19 - Realizar una operación que filtre con una operación de tipo Array.

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

canal = input("Introduce un canal para buscar (ej: Instagram, WhatsApp, Patio): ")

# Operación de tipo Array: busca documentos cuyo array 'canales' contenga el valor indicado
filtro = {"canales": canal}
resultados = list(coleccion.find(filtro))

print("Filtro usado (el array 'canales' contiene el valor):", filtro)
print("Número de documentos encontrados:", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
