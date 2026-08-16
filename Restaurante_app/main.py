from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.usuario import Usuario

def main():
    restaurante = Restaurante()
    opciones = (
        "1. Registrar producto",
        "2. Buscar producto",
        "3. Actualizar producto",
        "4. Eliminar producto",
        "5. Listar productos",
        "6. Registrar usuario",
        "7. Listar usuarios",
        "8. Mostrar categorías",
        "9. Salir"
    )  # tupla estable

    menu = {str(i+1): opciones[i] for i in range(len(opciones))}  # diccionario clave→valor

    while True:
        print("\n=== SISTEMA DE RESTAURANTE ===")
        for op in opciones:
            print(op)
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            codigo = input("Código: ")
            nombre = input("Nombre: ")
            categoria = input("Categoría: ")
            precio = float(input("Precio: "))
            try:
                restaurante.registrar_producto(Producto(codigo, nombre, categoria, precio))
                print("Producto registrado.")
            except ValueError as e:
                print(e)

        elif opcion == "2":
            codigo = input("Código a buscar: ")
            producto = restaurante.buscar_producto(codigo)
            print(producto if producto else "No encontrado.")

        elif opcion == "3":
            codigo = input("Código a actualizar: ")
            nombre = input("Nuevo nombre (Enter para omitir): ") or None
            categoria = input("Nueva categoría (Enter para omitir): ") or None
            precio = input("Nuevo precio (Enter para omitir): ")
            precio = float(precio) if precio else None
            try:
                restaurante.actualizar_producto(codigo, nombre, categoria, precio)
                print("Producto actualizado.")
            except ValueError as e:
                print(e)

        elif opcion == "4":
            codigo = input("Código a eliminar: ")
            restaurante.eliminar_producto(codigo)
            print("Producto eliminado.")

        elif opcion == "5":
            for p in restaurante.listar_productos():
                print(p)

        elif opcion == "6":
            identificacion = input("Identificación: ")
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            try:
                restaurante.registrar_usuario(Usuario(identificacion, nombre, correo))
                print("Usuario registrado.")
            except ValueError as e:
                print(e)

        elif opcion == "7":
            for u in restaurante.listar_usuarios():
                print(u)

        elif opcion == "8":
            print("Categorías únicas:", restaurante.categorias_unicas())

        elif opcion == "9":
            print("Saliendo...")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
