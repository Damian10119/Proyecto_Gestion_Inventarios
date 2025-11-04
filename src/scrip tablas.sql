-- Tabla proveedores
CREATE TABLE proveedores (
    id_proveedor SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    direccion TEXT,
    email VARCHAR(100)
);

-- Tabla productos
CREATE TABLE productos (
    id_producto SERIAL PRIMARY KEY,
    nombre_modelo VARCHAR(100) NOT NULL,
    marca VARCHAR(50) NOT NULL,
    almacenamiento INT NOT NULL,
    ram INT NOT NULL,
    color VARCHAR(30),
    precio_unitario DECIMAL(10,2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    descripcion TEXT
);

-- Tabla clientes
CREATE TABLE clientes (
    id_cliente SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100),
    cedula VARCHAR(20),
    email VARCHAR(100),
    telefono VARCHAR(20)
);

-- Tabla compras
CREATE TABLE compras (
    id_compra SERIAL PRIMARY KEY,
    id_proveedor INT NOT NULL REFERENCES proveedores(id_proveedor),
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(12,2) NOT NULL
);

-- Tabla compra_productos
CREATE TABLE compra_productos (
    id_compra INT NOT NULL REFERENCES compras(id_compra),
    id_producto INT NOT NULL REFERENCES productos(id_producto),
    cantidad INT NOT NULL,
    precio_compra DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(12,2) GENERATED ALWAYS AS (cantidad * precio_compra) STORED,
    PRIMARY KEY (id_compra, id_producto)
);

-- Tabla ventas
CREATE TABLE ventas (
    id_venta SERIAL PRIMARY KEY,
    id_cliente INT NOT NULL REFERENCES clientes(id_cliente),
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(12,2) NOT NULL,
    iva DECIMAL(12,2) DEFAULT 0,
    descuento DECIMAL(12,2) DEFAULT 0,
    total_final DECIMAL(12,2) GENERATED ALWAYS AS (total + iva - descuento) STORED
);

-- Tabla ventas_productos
CREATE TABLE ventas_productos (
    id_venta INT NOT NULL REFERENCES ventas(id_venta),
    id_producto INT NOT NULL REFERENCES productos(id_producto),
    cantidad INT NOT NULL,
    precio_venta DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(12,2) GENERATED ALWAYS AS (cantidad * precio_venta) STORED,
    PRIMARY KEY (id_venta, id_producto)
);
