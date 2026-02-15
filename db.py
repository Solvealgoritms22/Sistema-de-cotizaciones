import sqlite3
import os

class GestorDB:
    """
    Clase encargada de manejar la conexión y operaciones básicas 
    en la base de datos SQLite. Usamos el patrón Singleton para
    asegurar una única conexión durante la ejecución.
    """
    _instancia = None
    _nombre_db = "sistema_cotizaciones.db"

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super(GestorDB, cls).__new__(cls)
            cls._instancia._conexion = sqlite3.connect(cls._nombre_db, check_same_thread=False)
            cls._instancia._crear_tablas()
        return cls._instancia

    def _crear_tablas(self):
        """Preparamos las tablas necesarias si no existen."""
        cursor = self._conexion.cursor()
        
        # Tabla de Clientes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                correo TEXT,
                telefono TEXT
            )
        ''')

        # Tabla de Productos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                precio_unitario REAL NOT NULL
            )
        ''')

        # Tabla de Cotizaciones
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cotizaciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente_id INTEGER,
                fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                total REAL,
                FOREIGN KEY (cliente_id) REFERENCES clientes (id)
            )
        ''')

        # Detalle de la Cotización (N a M entre Cotización y Producto)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS item_cotizacion (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cotizacion_id INTEGER,
                producto_id INTEGER,
                cantidad INTEGER,
                precio_aplicado REAL,
                FOREIGN KEY (cotizacion_id) REFERENCES cotizaciones (id),
                FOREIGN KEY (producto_id) REFERENCES productos (id)
            )
        ''')
        
        self._conexion.commit()

    def ejecutar(self, consulta, parametros=()):
        """Ejecuta una consulta que no devuelve resultados (INSERT, UPDATE)."""
        cursor = self._conexion.cursor()
        cursor.execute(consulta, parametros)
        self._conexion.commit()
        return cursor.lastrowid

    def consultar(self, consulta, parametros=()):
        """Ejecuta una consulta que devuelve resultados (SELECT)."""
        cursor = self._conexion.cursor()
        cursor.execute(consulta, parametros)
        return cursor.fetchall()
