# Catálogo de Documentos - Unidad Administrativa (Set A)

Proyecto DevOps que implementa una solución web local para visualizar un catálogo de documentos, consultar categorías y verificar el estado del servicio. La arquitectura está contenerizada, orquestada con Docker Compose y cuenta con un pipeline de Integración Continua (CI) mediante GitHub Actions.

## Arquitectura

- Frontend: Nginx:alpine (actúa como proxy inverso y servidor estático en el puerto 8080).
- API: Python Flask (servicio interno en el puerto 5000, no expuesto al host).
- Red Interna: `red-docs` (comunicación por nombre de servicio, sin usar `localhost`).
- Orquestación: Docker Compose.

## Requisitos Previos

- Docker Desktop instalado y activo.
- Git instalado.
- Navegador web moderno.

## Instalación y Ejecución

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/JonathanIACC/tarea-semana6.git
   cd tarea-semana6