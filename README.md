# Sistema de Cotizaciones Premium

Un sistema moderno, eficiente y profesional para la gestión de presupuestos comerciales, diseñado con una estética editorial y construido sobre una arquitectura robusta de Programación Orientada a Objetos (POO).

## 🚀 Tecnologías Usadas

### Backend
- **Python 3.x**: Lenguaje principal de lógica de negocio.
- **Flask**: Micro-framework para la gestión de la API web y rutas.
- **SQLite3**: Base de datos ligera y relacional para la persistencia de datos.

### Frontend
- **HTML5 & CSS3**: Estructura semántica y diseño "Modern Editorial" (Vanila CSS).
- **JavaScript (ES6+)**: Lógica asíncrona para una Experiencia de Aplicación de una Sola Página (SPA).
- **Lucide Icons**: Set de iconos vectoriales modernos y minimalistas.
- **Outfit (Google Fonts)**: Tipografía premium para una legibilidad superior.

## 📂 Estructura del Proyecto

- `app.py`: Servidor Flask y Endpoints de la API.
- `models.py`: Clases base (`Producto`, `Cliente`, `Cotizacion`) usando POO.
- `db.py`: Gestor de base de datos (Patrón Singleton).
- `services.py`: Lógica de negocio y servicios de datos.
- `main.py`: Versión alternativa del sistema para consola (CLI).
- `static/`:
    - `style.css`: Estilos visuales profesionales.
    - `app.js`: Controlador de la interfaz y peticiones API.
- `templates/`:
    - `index.html`: Página principal del sistema.

## 🛠️ Instalación y Uso

1. **Requisitos**: Tener instalado Python 3.
2. **Dependencias**: Instalar Flask.
   ```bash
   pip install flask
   ```
3. **Ejecutar**: Iniciar el servidor de desarrollo.
   ```bash
   python app.py
   ```
4. **Acceso**: Abrir en el navegador: `http://127.0.0.1:5000`

## ✨ Funcionalidades Clave

- **Gestión Integral**: Registro de clientes y catálogo de productos tecnológicos.
- **Asistente de Cotización**: Interfaz dinámica para añadir productos y calcular totales con IVA (15%) automáticamente.
- **Historial Interactivo**: Visualización de cotizaciones previas con estados vacíos inteligentes.
- **Acciones Rápidas**:
    - **Imprimir**: Genera un reporte limpio listo para PDF o papel.
    - **Eliminar**: Gestión de limpieza de registros obsoletos.
- **Diseño Responsivo**: Adaptado para trabajar cómodamente en pantallas de escritorio.
