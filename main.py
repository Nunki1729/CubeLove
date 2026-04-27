"""
    Program: Python rubik's cube
    Copyright (C) 2026 Javier Santiago (Nunki1729)
 
    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
    GNU General Public License for more details.
 
    You should have received a copy of the GNU General Public License
    along with this program. If not, see <https://www.gnu.org/licenses/>.
"""

import json
from CuboRubik_colorinchis import Cube


# =========================
# GUARDAR / CARGAR
# =========================

def save_cube(cube, filename="cube.json"):
    data = {
        "edges": cube._edge,
        "corners": cube._corner,
        "orientation": cube._orientation
    }

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

    print("Cubo guardado correctamente.")


def load_cube(filename="cube.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)

        cube = Cube()
        cube._edge = data["edges"]
        cube._corner = data["corners"]
        cube._orientation = data["orientation"]

        print("Cubo cargado correctamente.")
        return cube

    except FileNotFoundError:
        print("No existe archivo guardado.")
        return Cube()


# =========================
# MOVIMIENTOS
# =========================

def apply_moves(cube):
    print("Introduce movimientos (ej: U R U' F2) o 'exit':")
    
    while True:
        moves = input(">> ").strip()

        if moves.lower() == "exit":
            break

        try:
            cube.algorithm(moves.split())
        except Exception as e:
            print("Error en los movimientos:", e)


# =========================
# MENÚ
# =========================

def menu():
    cube = Cube()

    while True:
        print("\n===== MENÚ CUBO RUBIK =====")
        print("1. Ver cubo")
        print("2. Aplicar movimientos")
        print("3. Guardar cubo")
        print("4. Cargar cubo")
        print("5. Resetear cubo")
        print("0. Salir")

        option = input("Selecciona una opción: ")

        if option == "1":
            cube.view_colors()

        elif option == "2":
            apply_moves(cube)

        elif option == "3":
            save_cube(cube)

        elif option == "4":
            cube = load_cube()

        elif option == "5":
            cube = Cube()
            print("Cubo reiniciado.")

        elif option == "0":
            print("Saliendo...")
            break

        else:
            print("Opción no válida.")


# =========================
# EJECUCIÓN
# =========================

if __name__ == "__main__":
    menu()