# 🧮 Sistema de Gestión de Inventarios en Red con Control de Acceso por Usuario

Este proyecto implementa un **sistema de gestión de inventarios multiusuario** desarrollado con **Python**, **Tkinter** y **PostgreSQL**.  
Permite registrar, consultar y actualizar productos, gestionar usuarios con diferentes niveles de acceso y realizar el control de stock de manera centralizada en red.

---

## Descripción

El sistema fue diseñado para **optimizar la administración de inventarios** en entornos locales o de red, garantizando **seguridad, trazabilidad y facilidad de uso** mediante una interfaz gráfica intuitiva.

Incluye un **módulo de autenticación** que permite a cada usuario acceder solo a las funciones que le corresponden, así como un sistema de base de datos relacional en PostgreSQL para almacenar toda la información de manera persistente.

---

## Características principales

- **Control de acceso por usuario:** autenticación con credenciales seguras.  
- **Gestión completa de inventario:** registro, edición, búsqueda y eliminación de productos.  
- **Conectividad en red:** permite múltiples usuarios conectados a la misma base de datos.  
- **Base de datos PostgreSQL:** tablas estructuradas para productos, usuarios y movimientos.  
- **Interfaz gráfica desarrollada en Tkinter**, con menús, formularios y paneles de control.  
- **Reportes y estadísticas básicas** de inventario.  

---


## Base de datos

El archivo `script tablas.sql` incluye la definición de las tablas necesarias para el sistema:

- **usuarios:** credenciales, roles y permisos.  
- **productos:** información general del inventario (nombre, cantidad, precio, categoría).  
- **movimientos:** historial de entradas y salidas.  

Ejecuta este script en PostgreSQL antes de abrir la aplicación.


## Ejecución del sistema

1. Crea una base de datos en PostgreSQL (por ejemplo: `inventario_db`).  
2. Ejecuta el script `scrip tablas.sql` para crear las tablas.  
3. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt

4. Ejecuta la aplicación:

bash
Copiar código
python src/app.py

