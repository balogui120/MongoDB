from conector import ConectorMongoDB

"""
Script de datos de prueba.
Inserta documentos con la estructura necesaria para probar todos los puntos del ejercicio:
- Algunos documentos tienen tipo_acoso = None (punto 7).
- Algunos documentos NO tienen el campo 'descripcion' (punto 8).
- Campo numérico 'gravedad' (puntos 10 y 20).
- Campo array 'canales' (punto 19).
- Más de 10 documentos (punto 17).
"""

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

datos = [
    {
        "nombre": "Ana",
        "edad": 12,
        "clase": "1º ESO",
        "tipo_acoso": "Acoso Verbal",
        "gravedad": 3,
        "canales": ["Patio", "Aula"],
        "resuelto": False,
        "descripcion": "Insultos repetidos en clase.",
    },
    {
        "nombre": "Luis",
        "edad": 13,
        "clase": "2º ESO",
        "tipo_acoso": "Ciberacoso",
        "gravedad": 7,
        "canales": ["Instagram", "WhatsApp"],
        "resuelto": False,
        "descripcion": "Mensajes ofensivos por redes sociales.",
    },
    {
        "nombre": "Marta",
        "edad": 14,
        "clase": "2º ESO",
        "tipo_acoso": "Exclusión Social",
        "gravedad": 5,
        "canales": ["Aula"],
        "resuelto": True,
        "descripcion": "Aislamiento intencionado en el grupo.",
    },
    {
        "nombre": "Carlos",
        "edad": 15,
        "clase": "3º ESO",
        "tipo_acoso": "Acoso Físico",
        "gravedad": 9,
        "canales": ["Patio", "Pasillo"],
        "resuelto": False,
        "descripcion": "Empujones y daños a pertenencias.",
    },
    {
        "nombre": "Sofía",
        "edad": 13,
        "clase": "1º ESO",
        "tipo_acoso": "Ciberacoso",
        "gravedad": 6,
        "canales": ["TikTok", "WhatsApp"],
        "resuelto": False,
        "descripcion": "Difusión de rumores en redes.",
    },
    {
        "nombre": "Diego",
        "edad": 16,
        "clase": "4º ESO",
        "tipo_acoso": "Intimidación",
        "gravedad": 8,
        "canales": ["Pasillo"],
        "resuelto": True,
        "descripcion": "Amenazas para generar miedo.",
    },
    # Documento con tipo_acoso = None (para el punto 7)
    {
        "nombre": "Lucía",
        "edad": 12,
        "clase": "1º ESO",
        "tipo_acoso": None,
        "gravedad": 2,
        "canales": ["Aula"],
        "resuelto": False,
        "descripcion": "Caso en revisión, tipo de acoso aún no clasificado.",
    },
    # Documento con tipo_acoso = None (para el punto 7)
    {
        "nombre": "Pablo",
        "edad": 14,
        "clase": "3º ESO",
        "tipo_acoso": None,
        "gravedad": 4,
        "canales": ["Patio"],
        "resuelto": False,
        "descripcion": "Situación reportada sin clasificar.",
    },
    # Documento SIN el campo 'descripcion' (para el punto 8)
    {
        "nombre": "Elena",
        "edad": 13,
        "clase": "2º ESO",
        "tipo_acoso": "Acoso Verbal",
        "gravedad": 5,
        "canales": ["Aula", "Comedor"],
        "resuelto": False,
    },
    # Documento SIN el campo 'descripcion' (para el punto 8)
    {
        "nombre": "Hugo",
        "edad": 15,
        "clase": "4º ESO",
        "tipo_acoso": "Exclusión Social",
        "gravedad": 6,
        "canales": ["Comedor"],
        "resuelto": True,
    },
    # Más documentos para superar los 10 (punto 17)
    {
        "nombre": "Nora",
        "edad": 11,
        "clase": "1º ESO",
        "tipo_acoso": "Acoso Verbal",
        "gravedad": 1,
        "canales": ["Aula"],
        "resuelto": False,
        "descripcion": "Burlas ocasionales.",
    },
    {
        "nombre": "Iker",
        "edad": 17,
        "clase": "4º ESO",
        "tipo_acoso": "Ciberacoso",
        "gravedad": 10,
        "canales": ["Instagram", "X"],
        "resuelto": False,
        "descripcion": "Acoso continuado en varias redes.",
    },
]

resultado = coleccion.insert_many(datos)

print("Datos de prueba insertados correctamente.")
print("Cantidad de documentos insertados:", len(resultado.inserted_ids))
print("IDs insertados:")
for doc_id in resultado.inserted_ids:
    print(doc_id)

print("\nDocumentos insertados:")
for doc in coleccion.find({"_id": {"$in": resultado.inserted_ids}}):
    print(doc)
