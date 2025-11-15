#!/usr/bin/env python3
"""
Glosario Interactivo de Términos de Programación

Operaciones soportadas (usando diccionarios):
 - Acceder a un valor mediante su llave: d[key]
 - Verificar si una llave existe: key in d
 - Modificar o agregar: d[key] = nuevo_valor
 - Eliminar: del d[key]

Menú:
1. Buscar un término.
2. Agregar un nuevo término y su definición.
3. Modificar la definición de un término existente.
4. Eliminar un término.
5. Mostrar todos los términos y definiciones.
6. Salir.

El programa maneja errores y entradas inválidas con mensajes en español.
"""

import sys


def mostrar_menu():
	print("\n=== GLOSARIO INTERACTIVO ===")
	print("1. Buscar un término")
	print("2. Agregar un nuevo término")
	print("3. Modificar la definición de un término")
	print("4. Eliminar un término")
	print("5. Mostrar todos los términos")
	print("6. Salir")


def leer_opcion():
	try:
		opcion = input("Seleccione una opción (1-6): ").strip()
		return opcion
	except (EOFError, KeyboardInterrupt):
		print("\nEntrada interrumpida. Saliendo...")
		return '6'


def encontrar_llave_insensible(dic, termino):
	"""Busca una llave en el diccionario ignorando mayúsculas/minúsculas.
	Devuelve la llave real si existe, o None si no existe.
	"""
	termino_lower = termino.lower()
	for k in dic.keys():
		if k.lower() == termino_lower:
			return k
	return None


def buscar_termino(dic):
	termino = input("Término a buscar: ").strip()
	if not termino:
		print("Término vacío. Operación cancelada.")
		return
	llave = encontrar_llave_insensible(dic, termino)
	if llave is None:
		print(f"El término '{termino}' no está en el glosario.")
	else:
		print(f"{llave}: {dic[llave]}")


def agregar_termino(dic):
	termino = input("Nuevo término: ").strip()
	if not termino:
		print("Término vacío. Operación cancelada.")
		return
	llave = encontrar_llave_insensible(dic, termino)
	definicion = input("Definición: ").strip()
	if not definicion:
		print("Definición vacía. Operación cancelada.")
		return
	if llave is not None:
		print(f"El término '{llave}' ya existe con definición: {dic[llave]}")
		confirmar = input("¿Desea sobrescribirla? (s/n): ").strip().lower()
		if confirmar != 's':
			print("No se modificó la definición.")
			return
		dic[llave] = definicion
		print(f"Definición de '{llave}' actualizada.")
	else:
		dic[termino] = definicion
		print(f"Término '{termino}' agregado al glosario.")


def modificar_termino(dic):
	termino = input("Término a modificar: ").strip()
	if not termino:
		print("Término vacío. Operación cancelada.")
		return
	llave = encontrar_llave_insensible(dic, termino)
	if llave is None:
		print(f"El término '{termino}' no existe en el glosario.")
		return
	print(f"Definición actual de '{llave}': {dic[llave]}")
	nueva_def = input("Nueva definición: ").strip()
	if not nueva_def:
		print("Definición vacía. Operación cancelada.")
		return
	dic[llave] = nueva_def
	print(f"Definición de '{llave}' actualizada correctamente.")


def eliminar_termino(dic):
	termino = input("Término a eliminar: ").strip()
	if not termino:
		print("Término vacío. Operación cancelada.")
		return
	llave = encontrar_llave_insensible(dic, termino)
	if llave is None:
		print(f"El término '{termino}' no existe, no se puede eliminar.")
		return
	confirmar = input(f"¿Confirma eliminar '{llave}'? (s/n): ").strip().lower()
	if confirmar == 's':
		del dic[llave]
		print(f"Término '{llave}' eliminado.")
	else:
		print("Eliminación cancelada.")


def mostrar_todos(dic):
	if not dic:
		print("El glosario está vacío.")
		return
	print("\n--- Contenido del glosario ---")
	for k in sorted(dic.keys(), key=lambda s: s.lower()):
		print(f"{k}: {dic[k]}")
	print("--- Fin del glosario ---\n")


def main():
	# Diccionario inicial (puede dejarse vacío)
	glosario = {
		'Variable': 'Espacio en memoria que almacena un valor que puede cambiar durante la ejecución.',
		'Función': 'Conjunto de instrucciones que realiza una tarea y puede devolver un valor.',
		'Diccionario': 'Estructura de datos en Python que almacena pares llave:valor.'
	}

	while True:
		mostrar_menu()
		opcion = leer_opcion()
		if opcion == '1':
			buscar_termino(glosario)
		elif opcion == '2':
			agregar_termino(glosario)
		elif opcion == '3':
			modificar_termino(glosario)
		elif opcion == '4':
			eliminar_termino(glosario)
		elif opcion == '5':
			mostrar_todos(glosario)
		elif opcion == '6':
			print("Saliendo del glosario. ¡Hasta luego!")
			break
		else:
			print("Opción inválida. Introduzca un número entre 1 y 6.")


if __name__ == '__main__':
	try:
		main()
	except Exception as e:
		print(f"Ocurrió un error inesperado: {e}")
		sys.exit(1)

