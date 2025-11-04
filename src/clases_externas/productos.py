from bd.bd import BASESINGLETHO

class ProductoService:
    def __init__(self):
        self.db_instance = BASESINGLETHO()

    def obtener_producto_por_id(self, id_producto):
        conn = self.db_instance.get_connection()
        producto = None
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM productos WHERE id_producto = %s", (id_producto,))
                producto = cursor.fetchone()
                cursor.close()
            except Exception as e:
                print("Error al obtener producto:", e)
            finally:
                self.db_instance.release_connection(conn)
        return producto

    def actualizar_stock(self, id_producto, nueva_cantidad):
        conn = self.db_instance.get_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("UPDATE productos SET stock = %s WHERE id_producto = %s",
                               (nueva_cantidad, id_producto))
                conn.commit()
                cursor.close()
            except Exception as e:
                print("Error al actualizar stock:", e)
            finally:
                self.db_instance.release_connection(conn)

    def listar_productos(self):
        conn = self.db_instance.get_connection()
        productos = []
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM productos ORDER BY nombre_modelo")
                productos = cursor.fetchall()
                cursor.close()
            except Exception as e:
                print("Error al listar productos:", e)
            finally:
                self.db_instance.release_connection(conn)
        return productos

    def agregar_producto(self, nombre, marca, almacenamiento, ram, color, precio, stock):
        conn = self.db_instance.get_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO productos (nombre_modelo, marca, almacenamiento, ram, color, precio_unitario, stock) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                    (nombre, marca, almacenamiento, ram, color, precio, stock)
                )
                conn.commit()
                cursor.close()
                return True
            except Exception as e:
                print("Error al agregar producto:", e)
            finally:
                self.db_instance.release_connection(conn)
        return False

    def actualizar_producto(self, id_producto, nombre, marca, almacenamiento, ram, color, precio, stock):
        conn = self.db_instance.get_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute(
                    """UPDATE productos SET nombre_modelo=%s, marca=%s, almacenamiento=%s, ram=%s,
                               color=%s, precio_unitario=%s, stock=%s WHERE id_producto=%s""",
                    (nombre, marca, almacenamiento, ram, color, precio, stock, id_producto)
                )
                conn.commit()
                cursor.close()
                return True
            except Exception as e:
                print("Error al actualizar producto:", e)
            finally:
                self.db_instance.release_connection(conn)
        return False

    def eliminar_producto(self, id_producto):
        conn = self.db_instance.get_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM productos WHERE id_producto=%s", (id_producto,))
                conn.commit()
                cursor.close()
                return True
            except Exception as e:
                print("Error al eliminar producto:", e)
            finally:
                self.db_instance.release_connection(conn)
        return False
