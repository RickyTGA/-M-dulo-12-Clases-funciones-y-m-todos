import csv
import json
from pathlib import Path


def ensure_informacion_csv(path: Path):
    """Create `informacion.csv` with the required sample rows if it doesn't exist."""
    if path.exists():
        return
    rows = [
        ["cantante", "cancion", "año", "pais", "nombre"],
        ["Luis Fonsi", "Despacito", "2017", "Puerto Rico", "Luis Alfonso Rodríguez López-Cepero"],
        ["Shakira", "La Tortura", "2005", "Colombia", "Shakira Isabel Mebarak Ripoll"],
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


def read_and_print_cantantes(path: Path):
    """Read the CSV and print only the singer names (first column)."""
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            if row:
                # cantante is the first field
                print(row[0])


def write_mi_registro(path: Path):
    """Write a personal record and append three classmates to `mi_registro.txt`."""
    lines = [
        "TuNombre,25,desayuno",  # replace with your actual data if desired
        "Companero1,22,almuerzo",
        "Companero2,23,cena",
        "Companero3,21,desayuno",
    ]
    with path.open("w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


def create_and_dump_producto(path: Path):
    nuevo_producto = {
        "ID": 104,
        "Nombre": "Webcam",
        "Precio": 45.99,
        "Stock": 50,
    }
    with path.open("w", encoding="utf-8") as f:
        json.dump(nuevo_producto, f, ensure_ascii=False, indent=2)


def load_and_print_producto(path: Path):
    with path.open("r", encoding="utf-8") as f:
        data_cargada = json.load(f)
    print("Producto cargado desde JSON:")
    print(f"Nombre: {data_cargada.get('Nombre')}")
    print(f"Precio: {data_cargada.get('Precio')}")


def main():
    base = Path(__file__).resolve().parent

    # Part A/B: CSV
    csv_path = base / "informacion.csv"
    ensure_informacion_csv(csv_path)
    # Print only singers (cantantes)
    read_and_print_cantantes(csv_path)

    # Create mi_registro.txt (Part 1 expectations)
    mi_registro_path = base / "mi_registro.txt"
    write_mi_registro(mi_registro_path)

    # Part C/D: JSON
    producto_path = base / "producto_nuevo.json"
    create_and_dump_producto(producto_path)
    load_and_print_producto(producto_path)


if __name__ == "__main__":
    main()
"""Juntos: w = write/escribir o escribir, r = read/leer, A = appenda/anadir.
1. Reemplazar 'Megan,38,desayuno' con su nombre, edad, y su preferencia entre desayuno almuerzo, o cena.
2. Correr este codigo en su maquina local (que no tenga errores)
3. Verificar que se crea el archivo salida.txt, en el directorio actual, con sus datos.
"""

# w Funcion para escribir en el archivo
#def escribirDocumento(data):
#    with open("salida.txt", "w", encoding="utf-8") as fileToWriteTo:
#        fileToWriteTo.write(data + "\n")


# TODO 1:
# Reemplazar 'Megan,38,desayuno' con su nombre, edad, y su preferencia entre desayuno almuerzo, o cena.
#miEntrada = 'Megan,38,desayuno'
#escribirDocumento(miEntrada)

# TODO 2:
# a Despues de verificar el documento salida.txt, agregar 3 lineas con datos de companeros. 
"""def agregarAlDocumento(data):
    with open("salida.txt", "a") as fileToWriteTo:
        fileToWriteTo.write(data + "\n") 

        
# TODO 3: 
# r 

def leerDocumento():
    with open("salida.txt", "r") as fileToReadFrom:
        contenido = fileToReadFrom.read()
        print(contenido)

leerDocumento()

# TODO 4:
# Cambiar capitulo13.py a un archivo de csv. Usarlo para que imprima solo los cantantes. 


#TODO 5:
# Crear codigo para hace otra cosa con el archiva .csv"""