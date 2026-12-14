from conector import ConectorMongoDB

# 20 - Realizar una operación que filtre con una operación de tipo Evaluation, que no sea regex.
# Se usa $mod (operador de evaluación): gravedad divisible por 2 (gravedad par).

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

divisor = int(input("Introduce el divisor (ej: 2): "))
resto = int(input("Introduce el resto esperado (ej: 0 para pares): "))

# $mod es un operador de evaluación (Evaluation) distinto de $regex
filtro = {"gravedad": {"$mod": [divisor, resto]}}
resultados = list(coleccion.find(filtro))

print("Filtro usado ($mod - evaluación, no regex):", filtro)
print(f"Número de documentos encontrados (gravedad mod {divisor} == {resto}):", len(resultados))
print("Documentos encontrados:")
for doc in resultados:
    print(doc)
