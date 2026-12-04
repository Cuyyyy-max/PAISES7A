-- Ejecutar dentro de la base existente Paises_7A.
-- No crea ni cambia el nombre de la base de datos.
USE Paises_7A;

CREATE TABLE IF NOT EXISTS paises (
    pais_id INT NOT NULL AUTO_INCREMENT,
    pais_descripcion VARCHAR(50) NOT NULL,
    PRIMARY KEY (pais_id),
    UNIQUE KEY uq_paises_descripcion (pais_descripcion)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS provincias (
    pro_id INT NOT NULL AUTO_INCREMENT,
    pais_id INT NOT NULL,
    pro_descripcion VARCHAR(50) NOT NULL,
    PRIMARY KEY (pro_id),
    KEY idx_provincias_pais_id (pais_id),
    CONSTRAINT fk_provincias_paises
        FOREIGN KEY (pais_id) REFERENCES paises (pais_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
