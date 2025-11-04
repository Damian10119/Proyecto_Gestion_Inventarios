from bd.bd import BASESINGLETHO

class ClienteService:
    def __init__(self):
        self.db_instance = BASESINGLETHO()

    def obtener_cliente_por_id(self, id_cliente):
        conn = self.db_instance.get_connection()
        cliente = None
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM clientes WHERE id_cliente = %s", (id_cliente,))
                cliente = cursor.fetchone()
                cursor.close()
            except Exception as e:
                print("Error al obtener cliente:", e)
            finally:
                self.db_instance.release_connection(conn)
        return cliente

    def listar_clientes(self):
        conn = self.db_instance.get_connection()
        clientes = []
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM clientes ORDER BY nombre")
                clientes = cursor.fetchall()
                cursor.close()
            except Exception as e:
                print("Error al listar clientes:", e)
            finally:
                self.db_instance.release_connection(conn)
        return clientes

    def agregar_cliente(self, nombre, apellido, cedula, email, telefono):
            conn = self.db_instance.get_connection()
            if conn:
                try:
                    cursor = conn.cursor()
                    cursor.execute(
                        "INSERT INTO clientes (nombre, apellido, cedula, email, telefono) VALUES (%s, %s, %s, %s, %s)",
                        (nombre, apellido, cedula, email, telefono)
                    )
                    conn.commit()
                    cursor.close()
                    return True
                except Exception as e:
                    print("Error al agregar cliente:", e)
                finally:
                    self.db_instance.release_connection(conn)
            return False

    def actualizar_cliente(self, id_cliente, nombre, apellido, cedula, email, telefono):
            conn = self.db_instance.get_connection()
            if conn:
                try:
                    cursor = conn.cursor()
                    cursor.execute(
                        """UPDATE clientes SET nombre=%s, apellido=%s, cedula=%s, email=%s, telefono=%s
                        WHERE id_cliente=%s""",
                        (nombre, apellido, cedula, email, telefono, id_cliente)
                    )
                    conn.commit()
                    cursor.close()
                    return True
                except Exception as e:
                    print("Error al actualizar cliente:", e)
                finally:
                    self.db_instance.release_connection(conn)
            return False

    def eliminar_cliente(self, id_cliente):
            conn = self.db_instance.get_connection()
            if conn:
                try:
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM clientes WHERE id_cliente=%s", (id_cliente,))
                    conn.commit()
                    cursor.close()
                    return True
                except Exception as e:
                    print("Error al eliminar cliente:", e)
                finally:
                    self.db_instance.release_connection(conn)
            return False
