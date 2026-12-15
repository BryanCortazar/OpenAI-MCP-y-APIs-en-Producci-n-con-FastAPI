# OpenAI-MCP-y-APIs-en-Producci-n-con-FastAPI
Prácticas y proyecto integrador del diplomado OpenAI, MCP y APIs en Producción con FastAPI: consumo de la API de OpenAI, herramientas con Model Context Protocol, APIs documentadas con Swagger y despliegue con Docker, Gunicorn y Nginx.

## Práctica: API Hola mundo

API mínima construida con FastAPI que expone un único endpoint versionado, `GET /api/v1/hola_mundo`, que responde con código 200 y el JSON:

```json
{"message": "Hola mundo"}
```

## Instalación

1. Clonar el repositorio y entrar en la carpeta:

   ```powershell
   git clone https://github.com/BryanCortazar/OpenAI-MCP-y-APIs-en-Producci-n-con-FastAPI.git
   cd OpenAI-MCP-y-APIs-en-Producci-n-con-FastAPI
   ```

2. Crear el entorno virtual:

   ```powershell
   python -m venv venv
   ```

3. Activar el entorno virtual:

   ```powershell
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # Si PowerShell bloquea la activación:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

   # Linux / macOS
   source venv/bin/activate
   ```

4. Instalar las dependencias:

   ```powershell
   pip install -r requirements.txt
   ```

## Ejecución

```powershell
uvicorn main:app --reload
```

## Rutas

| Ruta | Descripción |
|------|-------------|
| http://127.0.0.1:8000/api/v1/hola_mundo | Endpoint GET que regresa `{"message": "Hola mundo"}` |
| http://127.0.0.1:8000/docs | Documentación interactiva (Swagger UI) |
