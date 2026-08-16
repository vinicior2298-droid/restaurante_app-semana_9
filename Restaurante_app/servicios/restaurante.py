from modelos.producto import Producto
from modelos.usuario import Usuario

class Restaurante:
    def __init__(self):
        self.productos = []   # lista dinámica de productos
        self.usuarios = []    # lista dinámica de usuarios

    # --- Productos ---
    def registrar_producto(self, producto: Producto):
        if any(p.codigo == producto.codigo for p in self.productos):
            raise ValueError("Código de producto duplicado")
        self.productos.append(producto)

    def buscar_producto(self, codigo: str):
        return next((p for p in self.productos if p.codigo == codigo), None)

    def actualizar_producto(self, codigo: str, nombre=None, categoria=None, precio=None):
        producto = self.buscar_producto(codigo)
        if producto:
            if nombre: producto.nombre = nombre
            if categoria: producto.categoria = categoria
            if precio: producto.precio = precio
        else:
            raise ValueError("Producto no encontrado")

    def eliminar_producto(self, codigo: str):
        self.productos = [p for p in self.productos if p.codigo != codigo]

    def listar_productos(self):
        return self.productos

    def categorias_unicas(self):
        return {p.categoria for p in self.productos}  # conjunto sin duplicados

    # --- Usuarios ---
    def registrar_usuario(self, usuario: Usuario):
        if any(u.identificacion == usuario.identificacion for u in self.usuarios):
            raise ValueError("Identificación de usuario duplicada")
        self.usuarios.append(usuario)

    def listar_usuarios(self):
        return self.usuarios
