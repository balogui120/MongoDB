from conector import ConectorMongoDB

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

grupo = {
    "clase": "1º ESO",
    "nombre": "Alumno Demo",
    "edad": 12,
    "tipo_acoso": "Acoso Verbal",
    "gravedad": 3,
    "canales": ["Patio"],
    "resuelto": False,
    "descripcion": "Registro de ejemplo insertado por el script 1",
}

resultado = coleccion.insert_one(grupo)

print("Registro insertado correctamente.")
print("ID insertado:", resultado.inserted_id)

documento = coleccion.find_one({"_id": resultado.inserted_id})
print("Documento insertado:")
print(documento)
