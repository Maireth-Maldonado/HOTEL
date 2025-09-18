-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: localhost
-- Tiempo de generación: 11-09-2025 a las 22:48:03
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `hotel_cariongo_db`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estado`
--

CREATE TABLE `estado` (
  `estado` int(3) NOT NULL COMMENT 'Estado de la habitación',
  `descripcion` varchar(255) NOT NULL COMMENT 'Descripción del estado'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci COMMENT='Tabla de estados de la habitación';

--
-- Volcado de datos para la tabla `estado`
--

INSERT INTO `estado` (`estado`, `descripcion`) VALUES
(1, 'Disponible'),
(2, 'Mantenimiento'),
(3, 'Ocupada'),
(4, 'Reservada');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `habitacion`
--

CREATE TABLE `habitacion` (
  `cod_hab` varchar(7) NOT NULL COMMENT 'Código de la habitación',
  `estado` int(3) NOT NULL COMMENT 'Estado de la habitación',
  `capacidad` int(2) UNSIGNED NOT NULL COMMENT 'Capacidad de la habitación',
  `precio_dia` decimal(10,2) UNSIGNED NOT NULL COMMENT 'Precio por dia de la habitación',
  `tipo_hab` int(3) NOT NULL COMMENT 'Tipo de Habitación',
  `detalles` varchar(255) NOT NULL COMMENT 'Detalles de la habitación'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci COMMENT='Tabla de Habitaciones';

--
-- Volcado de datos para la tabla `habitacion`
--

INSERT INTO `habitacion` (`cod_hab`, `estado`, `capacidad`, `precio_dia`, `tipo_hab`, `detalles`) VALUES
('HAB001', 1, 2, 120.00, 2, 'Habitación matrimonial con cama king size tv y baño privado'),
('HAB002', 3, 2, 100.00, 3, 'Habitación doble con dos camas individuales y vista al jardín'),
('HAB003', 4, 4, 180.00, 4, 'Suite familiar con dos habitaciones y sala de estar'),
('HAB004', 2, 1, 80.00, 1, 'Habitación individual con cama individual y escritorio'),
('HAB005', 1, 3, 150.00, 2, 'Habitación matrimonial de lujo con jacuzzi'),
('HAB006', 3, 3, 160.00, 4, 'Habitación triple ideal para grupos pequeños');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `huesped`
--

CREATE TABLE `huesped` (
  `cedula` varchar(12) NOT NULL COMMENT 'Cédula del huésped',
  `nombres` varchar(100) NOT NULL COMMENT 'Nombres del huésped',
  `apellidos` varchar(100) NOT NULL COMMENT 'Apellidos del huésped',
  `telefono` varchar(20) NOT NULL COMMENT 'Teléfono del huésped',
  `correo` varchar(255) NOT NULL COMMENT 'Email del huésped'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci COMMENT='Tabla de huéspedes ';

--
-- Volcado de datos para la tabla `huesped`
--

INSERT INTO `huesped` (`cedula`, `nombres`, `apellidos`, `telefono`, `correo`) VALUES
('V-23544007', 'Victor', 'Meneses', '+58 4247500641', 'pepetilinsexo@gmail.com'),
('V-29928579', 'Lusney', 'Guerrero', '+58 4247293756', 'pyta@gmail.com'),
('V-31230', 'Adasd', 'Adasdadad', '+58 23324', '23adada'),
('V-31386943', 'Carlos Julio', 'Quiroz Morales', '+58 4147364094', 'carlosjulioquirozmorales@gmail.com'),
('V-31800328', 'Juan Smick', 'Herrera Morales', '+58 4247183997', 'smickminecraft@gmail.com'),
('V-31859828', 'Victor Alejandro', 'Duque Aguilar', '+1 4247183997', 'asdas@asdas.com'),
('V-32287351', 'Hannggie Maireth', 'Maldonado Corredor', '+58 4160911525', 'hannggiem@gmail.com');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `recibo`
--

CREATE TABLE `recibo` (
  `id_recibo` int(10) UNSIGNED NOT NULL COMMENT 'ID del recibo',
  `fecha_emision` date NOT NULL COMMENT 'Fecha de emisión del recibo',
  `total_noches` int(3) UNSIGNED NOT NULL COMMENT 'Total de noches ',
  `total_pago` decimal(10,2) UNSIGNED NOT NULL COMMENT 'Total del pago',
  `metodo_pago` varchar(20) NOT NULL COMMENT 'Metodo de pago',
  `estado_pago` varchar(20) NOT NULL COMMENT 'Estado del pago',
  `id_res` int(10) UNSIGNED NOT NULL COMMENT 'ID de la reservación'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci COMMENT='Tabla de recibos';

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `reserva`
--

CREATE TABLE `reserva` (
  `id_res` int(11) NOT NULL,
  `fecha_reserva` date NOT NULL,
  `fecha_entrada` date NOT NULL,
  `fecha_salida` date NOT NULL,
  `estado_res` varchar(20) NOT NULL,
  `cedula` varchar(20) NOT NULL,
  `cod_hab` varchar(10) NOT NULL,
  `tipo_pago` varchar(20) NOT NULL,
  `abono` decimal(10,2) DEFAULT 0.00
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

--
-- Volcado de datos para la tabla `reserva`
--

INSERT INTO `reserva` (`id_res`, `fecha_reserva`, `fecha_entrada`, `fecha_salida`, `estado_res`, `cedula`, `cod_hab`, `tipo_pago`, `abono`) VALUES
(1, '2025-08-08', '2025-08-08', '2025-08-09', 'Pendiente', 'V-31800328', 'HAB002', 'Abonar', 2.00),
(2, '2025-08-08', '2025-08-23', '2025-08-21', 'Confirmada', 'V-31386943', 'HAB004', 'Pagar al salir', 0.00),
(3, '2025-08-08', '2025-08-10', '2025-08-15', 'Pendiente', 'V-31386943', 'HAB006', 'Abonar', 0.01),
(4, '2025-08-08', '2025-08-08', '2025-08-11', 'Pendiente', 'V-31859828', 'HAB001', 'Abonar', 0.02),
(5, '2025-08-08', '2025-08-13', '2025-08-10', 'Pendiente', 'V-32287351', 'HAB001', 'Abonar', 4.00),
(6, '2025-09-11', '2025-09-26', '2025-09-22', 'Confirmada', 'V-29928579', 'HAB005', 'Pagar al salir', 0.00);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `rol`
--

CREATE TABLE `rol` (
  `id_rol` int(5) NOT NULL COMMENT 'ID del rol',
  `descripcion` varchar(25) NOT NULL COMMENT 'Descripción del rol'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci COMMENT='Tabla de roles';

--
-- Volcado de datos para la tabla `rol`
--

INSERT INTO `rol` (`id_rol`, `descripcion`) VALUES
(1, 'Administrador'),
(2, 'Recepcionista');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `tipo_habitacion`
--

CREATE TABLE `tipo_habitacion` (
  `tipo_hab` int(3) NOT NULL COMMENT 'Tipo de habitación',
  `descripcion` varchar(255) NOT NULL COMMENT 'Descripción de la habitación'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci COMMENT='Tabla de tipos de habitación';

--
-- Volcado de datos para la tabla `tipo_habitacion`
--

INSERT INTO `tipo_habitacion` (`tipo_hab`, `descripcion`) VALUES
(1, 'Doble'),
(2, 'Matrimonial'),
(3, 'Individual'),
(4, 'Suite');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL COMMENT 'Correo del usuario',
  `rol` int(5) NOT NULL COMMENT 'Rol del usuario'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `users`
--

INSERT INTO `users` (`id`, `username`, `password`, `email`, `rol`) VALUES
(2, 'admin', '$2b$12$5Y3BeXMqdP3PNBLfv9TcRuF2Sb70.UELocYogPlmPRNOFEI6PWkbW', 'hotelcariongo@gmail.com', 1),
(5, 'user', '$2b$12$/r7jrokol4PWnuHwYVrCCOKbK3QCb.BzCKnz6811GaAcadyvXJyf2', 'user@gmail.com', 2);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `estado`
--
ALTER TABLE `estado`
  ADD PRIMARY KEY (`estado`);

--
-- Indices de la tabla `habitacion`
--
ALTER TABLE `habitacion`
  ADD PRIMARY KEY (`cod_hab`),
  ADD KEY `FK_habitacion_estado` (`estado`),
  ADD KEY `FK_habitacion_tipo_habitacion` (`tipo_hab`);

--
-- Indices de la tabla `huesped`
--
ALTER TABLE `huesped`
  ADD PRIMARY KEY (`cedula`) COMMENT 'Cédula del huésped ';

--
-- Indices de la tabla `recibo`
--
ALTER TABLE `recibo`
  ADD PRIMARY KEY (`id_recibo`);

--
-- Indices de la tabla `reserva`
--
ALTER TABLE `reserva`
  ADD PRIMARY KEY (`id_res`),
  ADD KEY `cedula` (`cedula`),
  ADD KEY `cod_hab` (`cod_hab`);

--
-- Indices de la tabla `rol`
--
ALTER TABLE `rol`
  ADD PRIMARY KEY (`id_rol`);

--
-- Indices de la tabla `tipo_habitacion`
--
ALTER TABLE `tipo_habitacion`
  ADD PRIMARY KEY (`tipo_hab`);

--
-- Indices de la tabla `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD KEY `FK_rol_users` (`rol`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `recibo`
--
ALTER TABLE `recibo`
  MODIFY `id_recibo` int(10) UNSIGNED NOT NULL AUTO_INCREMENT COMMENT 'ID del recibo';

--
-- AUTO_INCREMENT de la tabla `reserva`
--
ALTER TABLE `reserva`
  MODIFY `id_res` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT de la tabla `rol`
--
ALTER TABLE `rol`
  MODIFY `id_rol` int(5) NOT NULL AUTO_INCREMENT COMMENT 'ID del rol', AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `habitacion`
--
ALTER TABLE `habitacion`
  ADD CONSTRAINT `FK_habitacion_estado` FOREIGN KEY (`estado`) REFERENCES `estado` (`estado`) ON UPDATE CASCADE,
  ADD CONSTRAINT `FK_habitacion_tipo_habitacion` FOREIGN KEY (`tipo_hab`) REFERENCES `tipo_habitacion` (`tipo_hab`) ON UPDATE CASCADE;

--
-- Filtros para la tabla `reserva`
--
ALTER TABLE `reserva`
  ADD CONSTRAINT `reserva_ibfk_1` FOREIGN KEY (`cedula`) REFERENCES `huesped` (`cedula`),
  ADD CONSTRAINT `reserva_ibfk_2` FOREIGN KEY (`cod_hab`) REFERENCES `habitacion` (`cod_hab`);

--
-- Filtros para la tabla `users`
--
ALTER TABLE `users`
  ADD CONSTRAINT `FK_rol_users` FOREIGN KEY (`rol`) REFERENCES `rol` (`id_rol`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
