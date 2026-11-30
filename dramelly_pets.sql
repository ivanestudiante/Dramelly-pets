-- 1. Crear y seleccionar la base de datos del usuario estudiante
CREATE DATABASE IF NOT EXISTS dramelly_pets
  CHARACTER SET utf8mb4 
  COLLATE utf8mb4_unicode_ci;

USE dramelly_pets;

-- 2. Tabla de Proveedores (Dramelly Pets)
CREATE TABLE IF NOT EXISTS proveedores (
    id_proveedor INT AUTO_INCREMENT PRIMARY KEY,
    nombre_empresa VARCHAR(100) NOT NULL,
    contacto_nombre VARCHAR(100),
    telefono VARCHAR(20),
    email VARCHAR(100) UNIQUE,
    direccion TEXT,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 3. Tabla de Clientes
CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    apellido VARCHAR(50) NOT NULL,
    telefono VARCHAR(20),
    email VARCHAR(100) UNIQUE,
    direccion TEXT,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 4. Tabla de Productos
CREATE TABLE IF NOT EXISTS productos (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    codigo_barra VARCHAR(50) UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    categoria ENUM('Alimento', 'Juguetes', 'Accesorios', 'Higiene', 'Medicamentos', 'Otros') DEFAULT 'Otros',
    precio_compra DECIMAL(10, 2) NOT NULL,
    precio_venta DECIMAL(10, 2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    id_proveedor INT,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_productos_proveedores 
        FOREIGN KEY (id_proveedor) 
        REFERENCES proveedores(id_proveedor) 
        ON DELETE SET NULL 
        ON UPDATE CASCADE
) ENGINE=InnoDB;

-- 5. Tabla Cabecera de Ventas
CREATE TABLE IF NOT EXISTS ventas (
    id_venta INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT,
    fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    metodo_pago ENUM('Efectivo', 'Tarjeta', 'Transferencia', 'Pago Movil') NOT NULL,
    total DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    CONSTRAINT fk_ventas_clientes 
        FOREIGN KEY (id_cliente) 
        REFERENCES clientes(id_cliente) 
        ON DELETE SET NULL 
        ON UPDATE CASCADE
) ENGINE=InnoDB;

-- 6. Tabla Detalle de Ventas
CREATE TABLE IF NOT EXISTS detalle_ventas (
    id_detalle INT AUTO_INCREMENT PRIMARY KEY,
    id_venta INT NOT NULL,
    id_producto INT NOT NULL,
    cantidad INT NOT NULL CHECK (cantidad > 0),
    precio_unitario DECIMAL(10, 2) NOT NULL,
    subtotal DECIMAL(10, 2) GENERATED ALWAYS AS (cantidad * precio_unitario) STORED,
    CONSTRAINT fk_detalle_ventas 
        FOREIGN KEY (id_venta) 
        REFERENCES ventas(id_venta) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
    CONSTRAINT fk_detalle_productos 
        FOREIGN KEY (id_producto) 
        REFERENCES productos(id_producto) 
        ON DELETE RESTRICT 
        ON UPDATE CASCADE
) ENGINE=InnoDB;

-- 4. Inserción de Datos Iniciales

-- Proveedores
INSERT INTO proveedores (nombre_empresa, contacto_nombre, telefono, email, direccion) VALUES
('Distribuidora PetLife', 'Carlos Mendoza', '0414-1112233', 'contacto@petlife.com', 'Av. Bolivar, Caracas'),
('Alimentos Caninos S.A.', 'María Fernández', '0424-2223344', 'ventas@alimentoscaninos.com', 'Zona Industrial 1, Valencia'),
('Accesorios Mascotas VIP', 'Roberto Gómez', '0412-3334455', 'roberto@mascotasvip.com', 'Calle 5, Maracaibo'),
('Farmacia Veterinaria San José', 'Elena Pérez', '0416-4445566', 'eperez@farmavet.com', 'Av. Lara, Barquisimeto'),
('Importadora Juguetes Pet', 'José Rodríguez', '0414-5556677', 'ventas@juguetespet.com', 'Centro Comercial Azul, San Cristóbal'),
('Nutrición Animal Pro', 'Ana Martínez', '0424-6667788', 'amartinez@nutrianimal.com', 'Av. Las Delicias, Maracay'),
('Higiene Pet Spa', 'Luis Sánchez', '0412-7778899', 'lsanchez@higienepet.com', 'Urb. El Bosque, Caracas'),
('Distribuciones Cat&Dog', 'Patricia Silva', '0416-8889900', 'psilva@catdog.com', 'Av. Principal, Puerto La Cruz'),
('Laboratorios VetCare', 'Gabriel Torres', '0414-9990011', 'gtorres@vetcare.com', 'Zona Industrial, Puerto Ordaz'),
('Inversiones Dramelly C.A.', 'Dramelly Ramos', '0424-0001122', 'dramelly@inversiones.com', 'Av. Universidad, Caracas');

-- Clientes
INSERT INTO clientes (nombre, apellido, telefono, email, direccion) VALUES
('Juan', 'Pérez', '0414-1002030', 'juan.perez@gmail.com', 'Urb. Los Palos Grandes, Caracas'),
('Laura', 'García', '0424-2003040', 'laura.garcia@hotmail.com', 'Calle Real, Chacao, Caracas'),
('Miguel', 'López', '0412-3004050', 'mlopez@yahoo.com', 'Av. Baralt, Caracas'),
('Sofia', 'Hernández', '0416-4005060', 'sofia.h@gmail.com', 'Urb. El Cafetal, Caracas'),
('Diego', 'Díaz', '0414-5006070', 'ddiaz@outlook.com', 'Colinas del Tamaco, Caracas'),
('Valentina', 'Morales', '0424-6007080', 'vmorales@gmail.com', 'Av. Francisco de Miranda, Caracas'),
('Andrés', 'Castillo', '0412-7008090', 'acastillo@hotmail.com', 'Urb. La Trinidad, Caracas'),
('Camila', 'Vargas', '0416-8009000', 'cvargas@gmail.com', 'Av. Victoria, Caracas'),
('Javier', 'Romero', '0414-9000011', 'jromero@outlook.com', 'Urb. Mañongo, Valencia'),
('Mariana', 'Rojas', '0424-0001122', 'mrojas@gmail.com', 'Calle 10, Barquisimeto');

-- Productos
INSERT INTO productos (codigo_barra, nombre, descripcion, categoria, precio_compra, precio_venta, stock, id_proveedor) VALUES
('75010001', 'Perrarina Adulto 15kg', 'Alimento completo para perros adultos raza grande', 'Alimento', 25.00, 35.00, 50, 2),
('75010002', 'Gatarina Cachorro 1.5kg', 'Alimento para gatitos hasta 12 meses', 'Alimento', 6.00, 9.50, 40, 6),
('75010003', 'Pelota de Goma Resistente', 'Juguete masticable para perros', 'Juguetes', 2.00, 4.50, 100, 5),
('75010004', 'Rascador para Gatos 3 Niveles', 'Torre de entrenamiento y descanso', 'Accesorios', 18.00, 28.00, 15, 3),
('75010005', 'Champú Antipulgas 500ml', 'Fórmula suave para perros y gatos', 'Higiene', 3.50, 6.00, 60, 7),
('75010006', 'Desparasitante Canino 10mg', 'Caja de 2 tabletas para parásitos internos', 'Medicamentos', 4.00, 7.50, 80, 4),
('75010007', 'Arnés y Correa para Perro L', 'Nylon reforzado con reflectivo', 'Accesorios', 7.00, 12.00, 30, 3),
('75010008', 'Arena para Gatos 5kg', 'Aglomerante con fragancia a lavanda', 'Higiene', 4.50, 7.50, 75, 8),
('75010009', 'Vitaminas Caninas 60 tabs', 'Suplemento nutricional multivitamínico', 'Medicamentos', 8.00, 14.00, 25, 9),
('75010010', 'Cama para Perro Mediana', 'Cojín lavable y acolchado', 'Accesorios', 12.00, 20.00, 20, 10);

-- Ventas
INSERT INTO ventas (id_cliente, metodo_pago, total) VALUES
(1, 'Efectivo', 39.50),
(2, 'Tarjeta', 28.00),
(3, 'Transferencia', 9.50),
(4, 'Pago Movil', 42.50),
(5, 'Efectivo', 7.50),
(6, 'Tarjeta', 55.00),
(7, 'Pago Movil', 12.00),
(8, 'Transferencia', 21.50),
(9, 'Efectivo', 14.00),
(10, 'Tarjeta', 40.00);

-- Detalle de Ventas
INSERT INTO detalle_ventas (id_venta, id_producto, cantidad, precio_unitario) VALUES
(1, 1, 1, 35.00),
(1, 3, 1, 4.50),
(2, 4, 1, 28.00),
(3, 2, 1, 9.50),
(4, 1, 1, 35.00),
(4, 8, 1, 7.50),
(5, 6, 1, 7.50),
(6, 10, 2, 20.00),
(6, 9, 1, 15.00),
(7, 7, 1, 12.00),
(8, 5, 1, 6.00),
(8, 8, 1, 7.50),
(8, 6, 1, 8.00),
(9, 9, 1, 14.00),
(10, 1, 1, 35.00),
(10, 3, 1, 5.00);
