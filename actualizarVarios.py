from conector import ConectorMongoDB

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

 
miquery = { "Tipo de Acoso": "Intimidación" }
nuevosValores = { "$set": { "Tipo de Acoso": "Acoso psicológico", "Descripción del tipo de acoso": "Humillaciones, manipulación, descalificaciones, amenazas o aislamiento social." } }

resultado = coleccion.update_many(miquery, nuevosValores)

for documento in coleccion.find({ "Tipo de Acoso": "Acoso psicológico" }):
    print(documento)
