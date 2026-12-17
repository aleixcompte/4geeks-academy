# Ollama y OpenWebUI en local

Práctica: A Complete Guide to Installing Ollama and OpenWebUI Locally (4Geeks Academy, Inteligencia Artificial Aplicada).

He configurado un chat de IA en mi ordenador, sin utilizar una API externa para generar las respuestas. OpenWebUI funciona en un contenedor Docker y se conecta a Ollama, que ejecuta Llama 3.2:1B localmente.

## Entorno

- Windows 11 Pro, 16 GB de RAM, Intel Core i7-10750H y NVIDIA GeForce GTX 1660 Ti.
- WSL 3.0.5.0, con Ubuntu 24.04 en modo WSL 2.
- Docker Desktop 4.103.0 y Docker Engine 29.10.2.
- Ollama 0.40.23 y modelo `llama3.2:1b` (1,32 GB).
- OpenWebUI: imagen `ghcr.io/open-webui/open-webui:main`.

## Instalación y ejecución

Desde PowerShell en Windows, con WSL 2 ya disponible:

```powershell
winget install --id Docker.DockerDesktop --exact --source winget
winget install --id Ollama.Ollama --exact --source winget
```

Después de iniciar Docker Desktop y Ollama, abrir una nueva terminal. Si PowerShell no reconoce los comandos, añadir sus rutas a la sesión actual:

```powershell
$env:Path = "$env:ProgramFiles\Docker\Docker\resources\bin;$env:LOCALAPPDATA\Programs\Ollama;$env:Path"
```

Comprobar ambos servicios:

```powershell
docker --context desktop-linux version
ollama --version
Invoke-RestMethod -Uri "http://127.0.0.1:11434/api/tags"
```

Descargar y probar el modelo:

```powershell
ollama pull llama3.2:1b
ollama list
ollama run llama3.2:1b "Explica en tres frases qué es la inteligencia artificial. Responde en español."
ollama ps
```

Crear el contenedor (solo la primera vez):

```powershell
docker --context desktop-linux run -d `
  -p 127.0.0.1:3000:8080 `
  --add-host=host.docker.internal:host-gateway `
  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 `
  -v open-webui:/app/backend/data `
  --name open-webui `
  --restart always `
  ghcr.io/open-webui/open-webui:main
```

El puerto 3000 está limitado al propio ordenador. El volumen conserva la configuración y las conversaciones.

Comprobar el contenedor y su conexión con la API de Ollama:

```powershell
docker --context desktop-linux ps
docker --context desktop-linux exec open-webui python -c "import urllib.request; print(urllib.request.urlopen('http://host.docker.internal:11434/api/tags', timeout=10).read().decode())"
```

Abrir http://localhost:3000, crear una cuenta local y seleccionar `llama3.2:1b`.

## Comprobaciones realizadas (17/12/2026)

- Docker Desktop mostró el motor activo y el cliente se comunicó con el servidor.
- Ollama descargó el modelo, comprobó su integridad SHA-256 y generó texto en español.
- `ollama ps` indicó 100 % GPU y 4096 tokens de contexto durante la prueba.
- El contenedor OpenWebUI quedó en estado `healthy`. La consulta desde el contenedor a la API de Ollama devolvió el modelo instalado.
- En OpenWebUI generé una historia sobre un gato detective, probé una tabla y una fórmula LaTeX y modifiqué la temperatura de 0,2 a 0,9 para regenerar una respuesta.

La tabla del ejemplo de Pitágoras contenía un error matemático, aunque su formato se mostró correctamente. La prueba de temperatura produjo nombres distintos en dos posiciones; una sola comparación no basta para atribuir el cambio únicamente a ese parámetro.

Durante la instalación, PowerShell no reconocía Docker; se localizó el ejecutable y se añadió su ruta al PATH. No fue necesario reinstalar WSL.

## Evidencias

- [Conversación con Llama 3.2:1B](evidencias/01-chat-local.png).
- [Tabla Markdown y fórmula LaTeX](evidencias/02-markdown-latex.png).
- Temperatura 0,2: [ajuste](evidencias/03-temperatura-02.png) y [respuesta](evidencias/04-respuesta-02.png).
- Temperatura 0,9: [ajuste](evidencias/05-temperatura-09.png) y [respuesta](evidencias/06-respuesta-09.png).

Las capturas se han recortado para excluir información ajena a la práctica. Las respuestas son del modelo local. Estado técnico: VERIFICADO mediante pruebas manuales. Entrega y validación en el campus pendientes de confirmar.
