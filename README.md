# Bot de Trading con Python y React

Este proyecto es un bot de trading automatizado que utiliza Python para el backend y React con TypeScript para el frontend. Permite a los usuarios configurar estrategias de trading, monitorear el rendimiento y visualizar datos del mercado a través de una interfaz de usuario intuitiva.

## Características

*   **Backend robusto:** Desarrollado en Python con Flask, SQLAlchemy para la gestión de la base de datos y CCXT para la integración con exchanges de criptomonedas.
*   **Frontend interactivo:** Interfaz de usuario construida con React y TypeScript, utilizando Material-UI para componentes y Chart.js para visualizaciones de datos.
*   **Gestión de estrategias:** Posibilidad de definir y ejecutar diversas estrategias de trading.
*   **Monitoreo en tiempo real:** Visualización de métricas y el estado del bot en vivo.
*   **Historial de operaciones:** Registro y consulta de todas las operaciones realizadas.

## Tecnologías Utilizadas

### Backend (Python)

*   **Framework:** Flask
*   **Base de Datos:** SQLAlchemy (ORM) con SQLite
*   **Integración con Exchanges:** CCXT
*   **Gestión de Entorno:** python-dotenv
*   **Análisis de Datos:** Pandas, NumPy
*   **Migraciones de BD:** Alembic

### Frontend (React)

*   **Framework:** React.js
*   **Lenguaje:** TypeScript
*   **Estilos/UI:** Material-UI (MUI), Emotion
*   **Peticiones HTTP:** Axios
*   **Gráficos:** Chart.js, React-Chartjs-2

## Estructura del Proyecto

El proyecto se divide en dos componentes principales:

*   `Bot/`: Contiene el código del backend de Python, la lógica del bot, la API y la gestión de la base de datos.
*   `Bot/frontend/`: Contiene la aplicación web de React que sirve como interfaz de usuario para interactuar con el bot.

## Configuración del Entorno e Instalación

Sigue estos pasos para configurar y ejecutar el bot de trading en tu máquina local.

### 1. Clonar el Repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd Bot
```

### 2. Configuración del Backend (Python)

1.  **Crear un Entorno Virtual:**
    Es altamente recomendable usar un entorno virtual para gestionar las dependencias de Python.
    ```bash
    python -m venv venv
    # En Windows
    .\venv\Scripts\activate
    # En macOS/Linux
    source venv/bin/activate
    ```

2.  **Instalar Dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configurar Variables de Entorno:**
    Crea un archivo `.env` en la raíz de la carpeta `Bot/` (al mismo nivel que `requirements.txt`). Este archivo contendrá tus claves API y otras configuraciones sensibles. **Nunca subas este archivo a tu repositorio público.**

    Ejemplo de `.env`:
    ```
    FLASK_APP=api.py
    FLASK_ENV=development
    SECRET_KEY=your_secret_key_here
    EXCHANGE_API_KEY=your_exchange_api_key
    EXCHANGE_SECRET=your_exchange_secret
    # Otras variables de configuración...
    ```
    Asegúrate de reemplazar los valores de ejemplo con tus propias claves y configuraciones.

4.  **Inicializar la Base de Datos (Opcional, si usas Alembic para migraciones):**
    Si el proyecto utiliza Alembic para migraciones de base de datos, es posible que necesites inicializarla o aplicar migraciones.
    ```bash
    # flask db init (si usas Flask-Migrate)
    # alembic upgrade head (si usas Alembic directamente)
    ```
    (Ajusta este paso según la configuración real de tu base de datos y migraciones).

5.  **Ejecutar el Servidor Backend:**
    ```bash
    uvicorn api:app --reload --host 0.0.0.0 --port 8000
    ```
    El backend estará disponible en `http://localhost:8000`.

### 3. Configuración del Frontend (React)

1.  **Navegar a la Carpeta del Frontend:**
    ```bash
    cd frontend
    ```

2.  **Instalar Dependencias:**
    ```bash
    npm install
    # o si usas Yarn
    # yarn install
    ```

3.  **Ejecutar la Aplicación Frontend:**
    ```bash
    npm start
    # o si usas Yarn
    # yarn start
    ```
    La aplicación frontend se abrirá en tu navegador, generalmente en `http://localhost:3000`.

## Uso

Una vez que tanto el backend como el frontend estén en ejecución:

1.  Abre tu navegador y navega a `http://localhost:3000`.
2.  Utiliza la interfaz para configurar tus estrategias, monitorear el bot y revisar el historial de operaciones.

## Contribución

Si deseas contribuir a este proyecto, por favor, sigue estos pasos:

1.  Haz un fork del repositorio.
2.  Crea una nueva rama (`git checkout -b feature/nueva-caracteristica`).
3.  Realiza tus cambios y commitea (`git commit -am 'feat: Añadir nueva característica'`).
4.  Sube tus cambios a tu fork (`git push origin feature/nueva-caracteristica`).
5.  Abre un Pull Request.

## Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo `LICENSE` para más detalles.
