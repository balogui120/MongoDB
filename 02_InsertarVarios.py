from conector import ConectorMongoDB

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

# Insertar varios documentos para materializar la BD y la colección
categoria = [
    {
        "Tipo de Acoso": "Acoso Verbal",
        "Descripción del tipo de acoso": "Insultos, burlas, motes ofensivos o amenazas verbales.",
    },
    {
        "Tipo de Acoso": "Ciberacoso",
        "Descripción del tipo de acoso": "Conductas de hostigamiento realizadas mediante medios digitales.",
    },
    {
        "Tipo de Acoso": "Exclusión Social",
        "Descripción del tipo de acoso": "Aislamiento intencionado o rechazo repetido dentro del grupo.",
    },
    {
        "Tipo de Acoso": "Acoso Físico",
        "Descripción del tipo de acoso": "Empujones, golpes o daños intencionados a pertenencias.",
    },
    {
        "Tipo de Acoso": "Intimidación",
        "Descripción del tipo de acoso": "Amenazas, coacciones o comportamientos destinados a generar miedo.",
    },
]

resultado = coleccion.insert_many(categoria)

print("Documentos insertados correctamente.")
print("IDs insertados:", resultado.inserted_ids)
print("Documentos insertados:")
for doc_id in resultado.inserted_ids:
    print(coleccion.find_one({"_id": doc_id}))
