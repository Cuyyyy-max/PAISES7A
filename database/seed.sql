-- Opcional; ejecutar una sola vez cuando se desee cargar los datos iniciales.
-- Es idempotente: no inserta nombres que ya existan.
USE Paises_7A;
SET NAMES utf8mb4;

INSERT INTO paises (pais_descripcion) SELECT 'Argentina' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Argentina');
INSERT INTO paises (pais_descripcion) SELECT 'Bolivia' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Bolivia');
INSERT INTO paises (pais_descripcion) SELECT 'Brasil' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Brasil');
INSERT INTO paises (pais_descripcion) SELECT 'Chile' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Chile');
INSERT INTO paises (pais_descripcion) SELECT 'Colombia' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Colombia');
INSERT INTO paises (pais_descripcion) SELECT 'Costa Rica' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Costa Rica');
INSERT INTO paises (pais_descripcion) SELECT 'Cuba' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Cuba');
INSERT INTO paises (pais_descripcion) SELECT 'Ecuador' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Ecuador');
INSERT INTO paises (pais_descripcion) SELECT 'El Salvador' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'El Salvador');
INSERT INTO paises (pais_descripcion) SELECT 'Guatemala' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Guatemala');
INSERT INTO paises (pais_descripcion) SELECT 'Haití' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Haití');
INSERT INTO paises (pais_descripcion) SELECT 'Honduras' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Honduras');
INSERT INTO paises (pais_descripcion) SELECT 'México' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'México');
INSERT INTO paises (pais_descripcion) SELECT 'Nicaragua' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Nicaragua');
INSERT INTO paises (pais_descripcion) SELECT 'Panamá' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Panamá');
INSERT INTO paises (pais_descripcion) SELECT 'Paraguay' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Paraguay');
INSERT INTO paises (pais_descripcion) SELECT 'Perú' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Perú');
INSERT INTO paises (pais_descripcion) SELECT 'República Dominicana' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'República Dominicana');
INSERT INTO paises (pais_descripcion) SELECT 'Uruguay' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Uruguay');
INSERT INTO paises (pais_descripcion) SELECT 'Venezuela' WHERE NOT EXISTS (SELECT 1 FROM paises WHERE pais_descripcion = 'Venezuela');

INSERT INTO provincias (pais_id, pro_descripcion)
SELECT p.pais_id, datos.nombre
FROM paises p
JOIN (
    SELECT 'Buenos Aires' AS nombre UNION ALL
    SELECT 'Catamarca' UNION ALL
    SELECT 'Chaco' UNION ALL
    SELECT 'Chubut' UNION ALL
    SELECT 'Córdoba' UNION ALL
    SELECT 'Corrientes' UNION ALL
    SELECT 'Entre Ríos' UNION ALL
    SELECT 'Formosa' UNION ALL
    SELECT 'Jujuy' UNION ALL
    SELECT 'La Pampa' UNION ALL
    SELECT 'La Rioja' UNION ALL
    SELECT 'Mendoza' UNION ALL
    SELECT 'Misiones' UNION ALL
    SELECT 'Neuquén' UNION ALL
    SELECT 'Río Negro' UNION ALL
    SELECT 'Salta' UNION ALL
    SELECT 'San Juan' UNION ALL
    SELECT 'San Luis' UNION ALL
    SELECT 'Santa Cruz' UNION ALL
    SELECT 'Santa Fe' UNION ALL
    SELECT 'Santiago del Estero' UNION ALL
    SELECT 'Tierra del Fuego' UNION ALL
    SELECT 'Tucumán' UNION ALL
    SELECT 'Ciudad Autónoma de Buenos Aires'
) AS datos
WHERE p.pais_descripcion = 'Argentina'
  AND NOT EXISTS (
      SELECT 1 FROM provincias pr
      WHERE pr.pais_id = p.pais_id
        AND pr.pro_descripcion = datos.nombre
  );
