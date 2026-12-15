import subprocess
import sys
import os

# Menú por consola para ejecutar cada punto por separado.
# Cada operación está en su propio script (se mantienen separados).

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

OPCIONES = {
    "0": ("Cargar datos de prueba (seed)", "00_seed_datos.py"),
    "1": ("Insertar un registro", "01_insertarRegistro.py"),
    "2": ("Insertar varios registros", "02_InsertarVarios.py"),
    "3": ("Actualizar un registro", "03_actualizarRegistro.py"),
    "4": ("Actualizar varios registros", "04_actualizarVarios.py"),
    "5": ("Buscar por un atributo", "05_buscar_un_atributo.py"),
    "6": ("Buscar por varios atributos", "06_buscar_varios_atributos.py"),
    "7": ("Buscar registros sin valores nulos en un atributo", "07_buscar_no_nulos.py"),
    "8": ("Buscar registros sin un atributo en concreto", "08_buscar_sin_atributo.py"),
    "9": ("Buscar por lista de valores ($in)", "09_buscar_lista_valores.py"),
    "10": ("Buscar por atributo numérico mayor que un valor ($gt)", "10_buscar_numerico_mayor.py"),
    "11": ("Buscar con condición OR ($or)", "11_buscar_or.py"),
    "12": ("Buscar registros que no cumplan una condición ($ne)", "12_buscar_no_cumple.py"),
    "13": ("Eliminar un registro", "13_eliminar_uno.py"),
    "14": ("Eliminar varios registros", "14_eliminar_varios.py"),
    "15": ("Búsqueda ordenada ascendente", "15_buscar_orden_asc.py"),
    "16": ("Búsqueda ordenada descendente", "16_buscar_orden_desc.py"),
    "17": ("Búsqueda limitada a 10 registros", "17_buscar_limit_10.py"),
    "18": ("Búsqueda con expresión regular ($regex)", "18_buscar_regex.py"),
    "19": ("Búsqueda con operación de tipo Array", "19_buscar_array.py"),
    "20": ("Búsqueda con operación de tipo Evaluation (no regex)", "20_buscar_evaluation.py"),
}


def mostrar_menu():
    print("\n=== MENÚ - EJERCICIO PRÁCTICO MONGODB ===")
    for clave in ["0"] + [str(i) for i in range(1, 21)]:
        descripcion, _ = OPCIONES[clave]
        print(f"{clave}. {descripcion}")
    print("q. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("\nElige una operación: ").strip()

        if opcion.lower() == "q":
            print("Saliendo...")
            break

        if opcion not in OPCIONES:
            print("Opción no válida. Inténtalo de nuevo.")
            continue

        descripcion, script = OPCIONES[opcion]
        script_path = os.path.join(BASE_DIR, script)

        if not os.path.exists(script_path):
            print(f"Error: no se encontró el script '{script}' en {BASE_DIR}.")
            continue

        print(f"\n--- Ejecutando: {descripcion} ({script}) ---\n")
        resultado = subprocess.run([sys.executable, script_path], cwd=BASE_DIR)
        print(f"\n--- Fin de la operación (código de salida: {resultado.returncode}) ---")


if __name__ == "__main__":
    main()
