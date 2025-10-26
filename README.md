# Monitor de Rendimiento del Sistema

Aplicación web para monitorear el rendimiento de tu PC en tiempo real.

## Características

- Monitoreo de CPU (uso, núcleos, frecuencia)
- Monitoreo de Memoria RAM (uso, disponible, total)
- Monitoreo de Disco (uso, espacio libre)
- Estadísticas de Red (datos enviados/recibidos)
- Información del Sistema
- Actualización automática cada 2 segundos
- Interfaz moderna y responsiva

## Instalación

1. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

1. Ejecuta el servidor:
```bash
python app.py
```

2. Abre tu navegador en:
```
http://localhost:5000
```

## Requisitos

- Python 3.6 o superior
- Flask
- psutil

## Características Técnicas

- Backend: Flask (Python)
- Frontend: HTML5, CSS3, JavaScript
- API REST para obtener métricas
- Actualización en tiempo real mediante polling
