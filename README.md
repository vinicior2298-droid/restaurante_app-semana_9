# Proyecto restaurante_app

**Estudiante:** Richard Morocho


## Descripción del sistema
El proyecto **restaurante_app** implementa un sistema básico para administrar productos y usuarios de un restaurante. Se desarrolla en Python bajo un enfoque modular, aplicando principios de Programación Orientada a Objetos y utilizando estructuras de datos para gestionar colecciones dinámicas y relaciones funcionales.


## Estructura del proyecto
restaurante_app/
├── modelos/
│   ├── init.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── init.py
│   └── restaurante.py
├── main.py
└── README.md


## Responsabilidad de los componentes
- **modelos/producto.py:** define la clase `Producto` con atributos como código, nombre, categoría y precio.  
- **modelos/usuario.py:** define la clase `Usuario` con atributos como identificación, nombre y correo.  
- **servicios/restaurante.py:** contiene la clase `Restaurante`, encargada de administrar las colecciones de productos y usuarios, así como las operaciones de registro, búsqueda, actualización, eliminación y listado.  
- **main.py:** punto de arranque del sistema, presenta el menú interactivo y coordina las operaciones con el servicio.  
- **README.md:** documenta la estructura, funcionamiento y aplicación de las estructuras de datos.


## Uso de estructuras de datos
- **List:** se utilizan listas para almacenar colecciones dinámicas de objetos `Producto` y `Usuario`.  
- **Tuple:** se emplea una tupla para representar el menú principal, ya que sus opciones permanecen estables durante la ejecución.  
- **Dict:** se usa un diccionario para relacionar las opciones del menú con sus descripciones o funciones correspondientes.  
- **Set:** se utiliza un conjunto para obtener y mostrar las categorías únicas de los productos registrados, evitando duplicados.


## Instrucciones de ejecución
1. Clonar o descargar el repositorio desde GitHub.  
2. Abrir una terminal en la carpeta del proyecto.  
3. Ejecutar el programa con: main.py
4. Interactuar con el menú para registrar, buscar, actualizar, eliminar y listar productos y usuarios.


## Reflexión
La correcta selección de estructuras de datos permite que el sistema sea eficiente, claro y mantenible. Las listas facilitan la administración de colecciones dinámicas, las tuplas garantizan estabilidad en información fija, los diccionarios permiten relaciones funcionales clave → valor y los conjuntos aseguran la obtención de datos únicos. Este enfoque demuestra cómo cada estructura responde a una necesidad concreta del problema, fortaleciendo la calidad del diseño y la escalabilidad del proyecto.