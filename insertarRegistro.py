from conector import ConectorMongoDB

conector = ConectorMongoDB()
cliente = conector.conectarse()
coleccion = conector.coleccion()

grupo = { "clase": "1º ESO" }

insercion = coleccion.insert_one(grupo)