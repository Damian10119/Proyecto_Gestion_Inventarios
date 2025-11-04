import tkinter as tk
from tkinter import ttk, messagebox
from clases_externas.clientes import ClienteService
from clases_externas.productos import ProductoService
from clases_externas.ventas import VentaService


# --------------------- ÁRBOL BINARIO PARA PRODUCTOS ---------------------
class NodoProducto:
    def __init__(self, producto):
        self.producto = producto   # producto es una tupla
        self.izq = None
        self.der = None


class ArbolProductos:
    def __init__(self):
        self.raiz = None

    def insertar(self, producto):
        """ Inserta un producto en el árbol por su ID """
        if not self.raiz:
            self.raiz = NodoProducto(producto)
        else:
            self._insertar_rec(self.raiz, producto)

    def _insertar_rec(self, nodo, producto):
        if producto[0] < nodo.producto[0]:  # producto[0] = ID
            if nodo.izq is None:
                nodo.izq = NodoProducto(producto)
            else:
                self._insertar_rec(nodo.izq, producto)
        else:
            if nodo.der is None:
                nodo.der = NodoProducto(producto)
            else:
                self._insertar_rec(nodo.der, producto)

    def buscar(self, id_producto):
        """ Busca un producto por ID """
        return self._buscar_rec(self.raiz, id_producto)

    def _buscar_rec(self, nodo, id_producto):
        if nodo is None:
            return None
        if nodo.producto[0] == id_producto:
            return nodo.producto
        elif id_producto < nodo.producto[0]:
            return self._buscar_rec(nodo.izq, id_producto)
        else:
            return self._buscar_rec(nodo.der, id_producto)

    def inorden(self):
        """ Devuelve lista de productos en orden por ID """
        lista = []
        self._inorden_rec(self.raiz, lista)
        return lista

    def _inorden_rec(self, nodo, lista):
        if nodo:
            self._inorden_rec(nodo.izq, lista)
            lista.append(nodo.producto)
            self._inorden_rec(nodo.der, lista)


# --------------------- LOGIN ---------------------
class Login:
    def __init__(self, root):
        self.root = root
        self.root.title("Acceso al Sistema")
        self.root.geometry("350x250")
        self.root.configure(bg="#ecf0f1")

        tk.Label(root, text="Usuario:", font=("Arial", 12)).pack(pady=10)
        self.entry_user = tk.Entry(root, font=("Arial", 12))
        self.entry_user.pack(pady=5)

        tk.Label(root, text="Contraseña:", font=("Arial", 12)).pack(pady=10)
        self.entry_pass = tk.Entry(root, font=("Arial", 12), show="*")
        self.entry_pass.pack(pady=5)

        tk.Button(root, text="Ingresar", bg="#27ae60", fg="white", font=("Arial", 12),
                  command=self.verificar_login).pack(pady=20)

        # Usuarios predefinidos: usuario : (contraseña, rol)
        self.usuarios = {
            "gerencia": ("199717", "Gerencia"),
            "damian": ("1234", "Ventas"),
            "hugo": ("1111", "Bodega")
        }

    def verificar_login(self):
        usuario = self.entry_user.get()
        clave = self.entry_pass.get()

        if usuario in self.usuarios and self.usuarios[usuario][0] == clave:
            rol = self.usuarios[usuario][1]
            messagebox.showinfo("Acceso permitido", f"Bienvenido {usuario}, Rol: {rol}")
            self.root.destroy()

            # Abrir el sistema con permisos según rol
            app_root = tk.Tk()
            SistemaInventario(app_root, rol)
            app_root.mainloop()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")


# --------------------- SISTEMA ---------------------
class SistemaInventario:
    def __init__(self, ventana, rol):
        self.ventana = ventana
        self.ventana.title("Sistema de Inventario")
        self.ventana.geometry("1000x600")
        self.ventana.configure(bg="#ecf0f1")

        self.rol = rol

        # Servicios
        self.productoService = ProductoService()
        self.clienteService = ClienteService()
        self.ventaService = VentaService()

        # Árbol binario de productos
        self.arbolProductos = ArbolProductos()

        # --- Pestañas ---
        tabControl = ttk.Notebook(self.ventana)
        self.tabProductos = ttk.Frame(tabControl)
        self.tabClientes = ttk.Frame(tabControl)
        self.tabVentas = ttk.Frame(tabControl)

        # Restricciones según rol
        if rol == "Gerencia":
            tabControl.add(self.tabProductos, text='Productos')
            tabControl.add(self.tabClientes, text='Clientes')
            tabControl.add(self.tabVentas, text='Ventas')
        elif rol == "Ventas":
            tabControl.add(self.tabClientes, text='Clientes')
            tabControl.add(self.tabVentas, text='Ventas')
        elif rol == "Bodega":
            tabControl.add(self.tabProductos, text='Productos')

        tabControl.pack(expand=1, fill="both")

        # Crear tabs dependiendo del rol
        if rol in ["Gerencia", "Bodega"]:
            self._crear_tab_productos()
        if rol in ["Gerencia", "Ventas"]:
            self._crear_tab_clientes()
            self._crear_tab_ventas()

    # --------------------- Productos ---------------------
    def _crear_tab_productos(self):
        frame = self.tabProductos
        tk.Label(frame, text="Productos", font=("Arial", 14, "bold")).pack(pady=10)

        self.tablaProductos = ttk.Treeview(
            frame,
            columns=("id", "nombre", "marca", "alm", "ram", "color", "precio", "stock"),
            show="headings",
            height=15
        )
        for col, text in zip(
            self.tablaProductos["columns"],
            ["ID", "Modelo", "Marca", "Almacenamiento", "RAM", "Color", "Precio", "Stock"]
        ):
            self.tablaProductos.heading(col, text=text)
            self.tablaProductos.column(col, width=100, anchor="center")
        self.tablaProductos.pack(pady=10, fill="x")

        botones_productos = tk.Frame(frame)
        botones_productos.pack(pady=10)
        tk.Button(botones_productos, text="Anadir Producto", bg="#27ae60", fg="white", command=self.abrir_add_producto).grid(row=0, column=0, padx=5)
        tk.Button(botones_productos, text="Eliminar Producto", bg="#c0392b", fg="white", command=self.eliminar_producto).grid(row=0, column=1, padx=5)
        tk.Button(botones_productos, text="Actualizar Producto", bg="#f39c12", fg="white", command=self.abrir_update_producto).grid(row=0, column=2, padx=5)
        tk.Button(botones_productos, text="Buscar Producto", bg="#8e44ad", fg="white", command=self.buscar_producto_arbol).grid(row=0, column=3, padx=5)
        tk.Button(frame, text="Actualizar Lista", bg="#3498db", fg="white", command=self.cargar_productos).pack(pady=5)

        self.cargar_productos()

    def cargar_productos(self):
        for fila in self.tablaProductos.get_children():
            self.tablaProductos.delete(fila)

        self.arbolProductos = ArbolProductos()  # Reiniciar el árbol
        productos = self.productoService.listar_productos()

        for p in productos:
            self.tablaProductos.insert("", "end", values=p)
            self.arbolProductos.insertar(p)   # Insertar en el árbol

    def abrir_add_producto(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Anadir Producto")
        ventana.geometry("400x500")

        campos = ["Modelo", "Marca", "Almacenamiento", "RAM", "Color", "Precio", "Stock"]
        entradas = {}

        for campo in campos:
            tk.Label(ventana, text=campo).pack(pady=5)
            entradas[campo] = tk.Entry(ventana)
            entradas[campo].pack(pady=5)

        def guardar():
            try:
                datos = [entradas[c].get() for c in campos]
                datos[5] = float(datos[5])  # precio
                datos[6] = int(datos[6])    # stock
                ok = self.productoService.agregar_producto(*datos)
                if ok:
                    messagebox.showinfo("Exito", "Producto anadido correctamente")
                    self.cargar_productos()
                    ventana.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo anadir: {e}")

        tk.Button(ventana, text="Guardar", bg="#27ae60", fg="white", command=guardar).pack(pady=10)

    def eliminar_producto(self):
        seleccionado = self.tablaProductos.selection()
        if not seleccionado:
            messagebox.showwarning("Atencion", "Seleccione un producto")
            return
        item = self.tablaProductos.item(seleccionado)
        id_producto = item["values"][0]
        if self.productoService.eliminar_producto(id_producto):
            messagebox.showinfo("Exito", "Producto eliminado")
            self.cargar_productos()

    def abrir_update_producto(self):
        seleccionado = self.tablaProductos.selection()
        if not seleccionado:
            messagebox.showwarning("Atencion", "Seleccione un producto")
            return
        item = self.tablaProductos.item(seleccionado)["values"]

        ventana = tk.Toplevel(self.ventana)
        ventana.title("Actualizar Producto")
        ventana.geometry("400x500")

        campos = ["Modelo", "Marca", "Almacenamiento", "RAM", "Color", "Precio", "Stock"]
        entradas = {}

        for i, campo in enumerate(campos, 1):
            tk.Label(ventana, text=campo).pack(pady=5)
            entradas[campo] = tk.Entry(ventana)
            entradas[campo].insert(0, item[i])
            entradas[campo].pack(pady=5)

        def actualizar():
            try:
                datos = [entradas[c].get() for c in campos]
                datos[5] = float(datos[5])
                datos[6] = int(datos[6])
                ok = self.productoService.actualizar_producto(item[0], *datos)
                if ok:
                    messagebox.showinfo("Exito", "Producto actualizado")
                    self.cargar_productos()
                    ventana.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo actualizar: {e}")

        tk.Button(ventana, text="Actualizar", bg="#f39c12", fg="white", command=actualizar).pack(pady=10)

    def buscar_producto_arbol(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Buscar Producto")
        ventana.geometry("300x200")

        tk.Label(ventana, text="Ingrese ID del producto:").pack(pady=5)
        entry_id = tk.Entry(ventana)
        entry_id.pack(pady=5)

        def buscar():
            try:
                id_producto = int(entry_id.get())
                producto = self.arbolProductos.buscar(id_producto)
                if producto:
                    messagebox.showinfo("Encontrado", f"Producto: {producto}")
                else:
                    messagebox.showwarning("No encontrado", "Producto no existe en el árbol")
            except:
                messagebox.showerror("Error", "Ingrese un ID válido")

        tk.Button(ventana, text="Buscar", bg="#3498db", fg="white", command=buscar).pack(pady=10)

    # --------------------- Clientes ---------------------
    def _crear_tab_clientes(self):
        frame = self.tabClientes
        tk.Label(frame, text="Clientes", font=("Arial", 14, "bold")).pack(pady=10)

        self.tablaClientes = ttk.Treeview(
            frame,
            columns=("id", "nombre", "apellido", "cedula", "email", "telefono"),
            show="headings",
            height=15
        )
        for col, text in zip(
            self.tablaClientes["columns"],
            ["ID", "Nombre", "Apellido", "Cedula", "Email", "Telefono"]
        ):
            self.tablaClientes.heading(col, text=text)
            self.tablaClientes.column(col, width=120, anchor="center")
        self.tablaClientes.pack(pady=10, fill="x")

        botones_clientes = tk.Frame(frame)
        botones_clientes.pack(pady=10)
        tk.Button(botones_clientes, text="Anadir Cliente", bg="#27ae60", fg="white", command=self.abrir_add_cliente).grid(row=0, column=0, padx=5)
        tk.Button(botones_clientes, text="Eliminar Cliente", bg="#c0392b", fg="white", command=self.eliminar_cliente).grid(row=0, column=1, padx=5)
        tk.Button(botones_clientes, text="Actualizar Cliente", bg="#f39c12", fg="white", command=self.abrir_update_cliente).grid(row=0, column=2, padx=5)
        tk.Button(frame, text="Actualizar Lista", bg="#3498db", fg="white", command=self.cargar_clientes).pack(pady=5)

        self.cargar_clientes()

    def cargar_clientes(self):
        for fila in self.tablaClientes.get_children():
            self.tablaClientes.delete(fila)
        clientes = self.clienteService.listar_clientes()
        for c in clientes:
            self.tablaClientes.insert("", "end", values=c)

    def abrir_add_cliente(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Anadir Cliente")
        ventana.geometry("400x400")

        campos = ["Nombre", "Apellido", "Cedula", "Email", "Telefono"]
        entradas = {}

        for campo in campos:
            tk.Label(ventana, text=campo).pack(pady=5)
            entradas[campo] = tk.Entry(ventana)
            entradas[campo].pack(pady=5)

        def guardar():
            try:
                datos = [entradas[c].get() for c in campos]
                ok = self.clienteService.agregar_cliente(*datos)
                if ok:
                    messagebox.showinfo("Exito", "Cliente anadido correctamente")
                    self.cargar_clientes()
                    ventana.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo anadir: {e}")

        tk.Button(ventana, text="Guardar", bg="#27ae60", fg="white", command=guardar).pack(pady=10)

    def eliminar_cliente(self):
        seleccionado = self.tablaClientes.selection()
        if not seleccionado:
            messagebox.showwarning("Atencion", "Seleccione un cliente")
            return
        item = self.tablaClientes.item(seleccionado)
        id_cliente = item["values"][0]
        if self.clienteService.eliminar_cliente(id_cliente):
            messagebox.showinfo("Exito", "Cliente eliminado")
            self.cargar_clientes()

    def abrir_update_cliente(self):
        seleccionado = self.tablaClientes.selection()
        if not seleccionado:
            messagebox.showwarning("Atencion", "Seleccione un cliente")
            return
        item = self.tablaClientes.item(seleccionado)["values"]

        ventana = tk.Toplevel(self.ventana)
        ventana.title("Actualizar Cliente")
        ventana.geometry("400x400")

        campos = ["Nombre", "Apellido", "Cedula", "Email", "Telefono"]
        entradas = {}

        for i, campo in enumerate(campos, 1):
            tk.Label(ventana, text=campo).pack(pady=5)
            entradas[campo] = tk.Entry(ventana)
            entradas[campo].insert(0, item[i])
            entradas[campo].pack(pady=5)

        def actualizar():
            try:
                datos = [entradas[c].get() for c in campos]
                ok = self.clienteService.actualizar_cliente(item[0], *datos)
                if ok:
                    messagebox.showinfo("Exito", "Cliente actualizado")
                    self.cargar_clientes()
                    ventana.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo actualizar: {e}")

        tk.Button(ventana, text="Actualizar", bg="#f39c12", fg="white", command=actualizar).pack(pady=10)

    # --------------------- Ventas ---------------------
    def _crear_tab_ventas(self):
        frame = self.tabVentas
        tk.Label(frame, text="Ventas y Productos Vendidos", font=("Arial", 14, "bold")).pack(pady=10)

        self.tablaVentas = ttk.Treeview(
            frame,
            columns=("id_venta", "fecha", "cliente", "id_producto", "cantidad", "precio", "subtotal"),
            show="headings",
            height=15
        )
        for col, text in zip(
            self.tablaVentas["columns"],
            ["ID Venta", "Fecha", "Cliente", "ID Producto", "Cantidad", "Precio", "Subtotal"]
        ):
            self.tablaVentas.heading(col, text=text)
            self.tablaVentas.column(col, width=100, anchor="center")
        self.tablaVentas.pack(pady=10, fill="x")

        botones = tk.Frame(frame)
        botones.pack(pady=10)
        tk.Button(botones, text="Anadir Venta", bg="#27ae60", fg="white", command=self.abrir_venta).grid(row=0, column=0, padx=10)
        tk.Button(botones, text="Actualizar Tabla", bg="#3498db", fg="white", command=self.cargar_ventas).grid(row=0, column=1, padx=10)

        self.cargar_ventas()

    def cargar_ventas(self):
        for fila in self.tablaVentas.get_children():
            self.tablaVentas.delete(fila)
        registros = self.ventaService.obtener_ventas_productos()
        for r in registros:
            self.tablaVentas.insert("", "end", values=r)

    def abrir_venta(self):
        ventanaAdd = tk.Toplevel(self.ventana)
        ventanaAdd.title("Anadir Venta")
        ventanaAdd.geometry("400x400")
        ventanaAdd.configure(bg="#ecf0f1")

        tk.Label(ventanaAdd, text="ID Cliente:").pack(pady=5)
        entry_cliente = tk.Entry(ventanaAdd)
        entry_cliente.pack(pady=5)

       


        tk.Label(ventanaAdd, text="ID Producto:").pack(pady=5)
        entry_producto = tk.Entry(ventanaAdd)
        entry_producto.pack(pady=5)

        tk.Label(ventanaAdd, text="Cantidad:").pack(pady=5)
        entry_cantidad = tk.Entry(ventanaAdd)
        entry_cantidad.pack(pady=5)

        def guardar_venta():
            try:
                id_cliente = int(entry_cliente.get())
                id_producto = int(entry_producto.get())
                cantidad = int(entry_cantidad.get())

                producto = self.productoService.obtener_producto_por_id(id_producto)
                if not producto:
                    messagebox.showerror("Error", "Producto no encontrado")
                    return

                stock_actual = producto[7]
                precio_unitario = producto[6]
                if cantidad > stock_actual:
                    messagebox.showerror("Error", f"No hay suficiente stock. Stock actual: {stock_actual}")
                    return

                total = precio_unitario * cantidad
                id_venta = self.ventaService.agregar_venta(id_cliente=id_cliente, total=total)
                if not id_venta:
                    messagebox.showerror("Error", "No se pudo registrar la venta")
                    return

                self.ventaService.agregar_venta_producto(id_venta, id_producto, cantidad, precio_unitario)
                self.productoService.actualizar_stock(id_producto, stock_actual - cantidad)
                self.cargar_ventas()
                messagebox.showinfo("Exito", "Venta realizada y stock actualizado correctamente")
                ventanaAdd.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo realizar la venta: {e}")

        tk.Button(ventanaAdd, text="Guardar Venta", bg="#27ae60", fg="white", command=guardar_venta).pack(pady=15)


# -------------------- Ejecutar --------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = Login(root)
    root.mainloop()
