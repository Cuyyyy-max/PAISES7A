from contextlib import contextmanager

import mysql.connector
from mysql.connector import Error as ErrorMySQL


class ErrorConexionDatos(RuntimeError):
    """Error de conexion o consulta a la base de datos."""


class BaseDatosMySQL:
    def __init__(self, configuracion):
        self.configuracion = configuracion

    @contextmanager
    def conexion(self):
        conexion = None
        try:
            conexion = mysql.connector.connect(**self.configuracion)
            yield conexion
        except ErrorMySQL as error:
            if conexion is not None:
                conexion.rollback()
            raise ErrorConexionDatos(str(error)) from error
        finally:
            if conexion is not None and conexion.is_connected():
                conexion.close()

    def consultar(self, sql, parametros=()):
        with self.conexion() as conexion:
            cursor = conexion.cursor(dictionary=True)
            try:
                cursor.execute(sql, parametros)
                return cursor.fetchall()
            finally:
                cursor.close()

    def ejecutar(self, sql, parametros=()):
        with self.conexion() as conexion:
            cursor = conexion.cursor()
            try:
                cursor.execute(sql, parametros)
                conexion.commit()
                return {
                    "id": cursor.lastrowid,
                    "filas_afectadas": cursor.rowcount,
                }
            finally:
                cursor.close()
