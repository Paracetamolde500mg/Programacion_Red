# Práctica 12: Cliente REST de Bitácora de Incidentes

**Autor:** Jorge Gael Hernández Marccd C:\Users\Jorge\OneDrive\Desktop\Practica12ial  
**Experiencia Educativa:** Programación en Red (NRC 19141) — LICIC, Universidad Veracruzana  

## 1. Descripción general

Cliente de consola desarrollado en Python que consume una API REST para gestionar activos de cómputo y registrar o resolver incidentes de ciberseguridad. La comunicación HTTP se encapsula en `cliente/api.py` utilizando la biblioteca `requests`, manteniendo desacoplada la presentación en consola del protocolo de red y del formato JSON.

> **Nota sobre la arquitectura:** El directorio `servicio/` (`servicio_minimo.py`) corresponde a la infraestructura de apoyo proporcionada en el material base y se conserva sin modificaciones.

## 2. Estructura del proyecto

```text
Practica12/
├── cliente/
│   ├── main.py          # Menú principal y manejo centralizado de excepciones
│   ├── api.py           # Capa de comunicación HTTP (GET, POST, PUT)
│   ├── activos.py       # Consulta y despliegue tabular de activos
│   ├── incidentes.py    # Captura y registro de incidentes
│   └── resoluciones.py  # Captura de acciones tomadas y cierre de incidentes
├── servicio/
│   └── servicio_minimo.py  # API REST proporcionada (Flask + SQLite)
├── evidencias/          # Capturas de pantalla de pruebas con curl y cliente
├── requirements.txt
├── .gitignore
└── README.md