from bd.bd import BASESINGLETHO

class VentaService:
    def __init__(self):
        self.db_instance = BASESINGLETHO()

    # --- Ventas ---
    def agregar_venta(self, id_cliente, total, fecha=None):
        connection = self.db_instance.get_connection()
        if connection:
            try:
                cursor = connection.cursor()
                if fecha:
                    cursor.execute("""
                        INSERT INTO ventas (id_cliente, total, fecha)
                        VALUES (%s, %s, %s)
                        RETURNING id_venta;
                    """, (id_cliente, total, fecha))
                else:
                    cursor.execute("""
                        INSERT INTO ventas (id_cliente, total)
                        VALUES (%s, %s)
                        RETURNING id_venta;
                    """, (id_cliente, total))
                id_generado = cursor.fetchone()[0]
                connection.commit()
                cursor.close()
                return id_generado
            except Exception as e:
                print("Error al agregar venta:", e)
                return None
            finally:
                self.db_instance.release_connection(connection)
        else:
            print("No se pudo obtener conexión a la base de datos.")
            return None




    def obtener_ventas(self):
        conn = self.db_instance.get_connection()
        ventas = []
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT v.id_venta, v.id_cliente, c.nombre, v.fecha, v.total, v.iva, v.descuento, v.total_final
                    FROM ventas v
                    JOIN clientes c ON v.id_cliente = c.id_cliente
                    ORDER BY v.fecha DESC
                """)
                ventas = cursor.fetchall()
                cursor.close()
            except Exception as e:
                print("Error al obtener ventas:", e)
            finally:
                self.db_instance.release_connection(conn)
        return ventas

    # --- Ventas Productos ---
    def agregar_venta_producto(self, id_venta, id_producto, cantidad, precio_venta):
        conn = self.db_instance.get_connection()
        if not conn:
            return
        try:
            # Registrar venta_producto
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO ventas_productos (id_venta, id_producto, cantidad, precio_venta)
                VALUES (%s, %s, %s, %s)
            """, (id_venta, id_producto, cantidad, precio_venta))
            conn.commit()
            cursor.close()
        except Exception as e:
            print("Error al agregar venta_producto:", e)
        finally:
            self.db_instance.release_connection(conn)

    def actualizar_venta_producto(self, id_venta, id_producto, cantidad, precio_venta):
        conn = self.db_instance.get_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE ventas_productos
                SET cantidad=%s, precio_venta=%s
                WHERE id_venta=%s AND id_producto=%s
            """, (cantidad, precio_venta, id_venta, id_producto))
            conn.commit()
            cursor.close()
        except Exception as e:
            print("Error al actualizar venta_producto:", e)
        finally:
            self.db_instance.release_connection(conn)

    def eliminar_venta_producto(self, id_venta, id_producto):
        conn = self.db_instance.get_connection()
        if not conn:
            return
        try:
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM ventas_productos WHERE id_venta=%s AND id_producto=%s
            """, (id_venta, id_producto))
            conn.commit()
            cursor.close()
        except Exception as e:
            print("Error al eliminar venta_producto:", e)
        finally:
            self.db_instance.release_connection(conn)

    def obtener_ventas_productos(self):
        connection = self.db_instance.get_connection()
        registros = []
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("""
                    SELECT vp.id_venta,
                        v.fecha,
                        c.nombre || ' ' || c.apellido AS cliente,
                        p.nombre_modelo AS producto,
                        vp.cantidad,
                        vp.precio_venta,
                        vp.subtotal
                    FROM ventas_productos vp
                    JOIN ventas v ON vp.id_venta = v.id_venta
                    JOIN clientes c ON v.id_cliente = c.id_cliente
                    JOIN productos p ON vp.id_producto = p.id_producto
                    ORDER BY v.fecha DESC
                """)
                registros = cursor.fetchall()
                cursor.close()
            except Exception as e:
                print("Error al obtener ventas:", e)
            finally:
                self.db_instance.release_connection(connection)
        return registros

