# Material base — Práctica 12: cliente de una API web

Este paquete permite ejecutar el servicio y abrir el cliente desde el inicio, pero **las funciones principales del cliente están incompletas intencionalmente**. El estudiante debe resolver los seis bloques marcados con `TODO`.

## 1. Qué ya está proporcionado

- Servicio Flask con SQLite, listo para ejecutarse.
- Activo inicial `PC-LAB-01` con ID `1`.
- Menú principal del cliente.
- Captura y validación básica de datos por consola.
- Manejo general de errores de conexión, tiempo de espera y respuestas HTTP.
- Estructura modular y constantes `BASE_URL` y `TIMEOUT`.

## 2. Qué debe programar el estudiante

| Archivo | Marca | Actividad |
|---|---|---|
| `cliente/api.py` | TODO 1 | Consultar activos con GET y devolver el JSON. |
| `cliente/api.py` | TODO 2 | Registrar un incidente con POST y un cuerpo JSON. |
| `cliente/api.py` | TODO 3 | Resolver un incidente con PUT y un cuerpo JSON. |
| `cliente/activos.py` | TODO 4 | Recorrer y presentar los activos. |
| `cliente/incidentes.py` | TODO 5 | Mostrar la confirmación del registro. |
| `cliente/resoluciones.py` | TODO 6 | Mostrar la confirmación de la resolución. |

En las tres funciones de `api.py` se debe usar `TIMEOUT`, verificar la respuesta con `raise_for_status()` y deserializar el JSON recibido. El menú ya controla las excepciones producidas por esas verificaciones.

**No se necesita modificar el servicio.** La evaluación se concentra en el cliente y en la comprensión del contrato HTTP.

## 3. Estructura

```text
material_base/
├── README.md
├── requirements.txt
├── .gitignore
├── cliente/
│   ├── main.py
│   ├── api.py
│   ├── activos.py
│   ├── incidentes.py
│   └── resoluciones.py
└── servicio/
    └── servicio_minimo.py
```

## 4. Instalación

Abre una terminal en la carpeta que contiene este README y crea un entorno virtual:

```bash
python -m venv .venv
```

Actívalo:

- Linux o macOS: `source .venv/bin/activate`
- Windows PowerShell: `.venv\Scripts\Activate.ps1`

Instala las dependencias:

```bash
pip install -r requirements.txt
```

## 5. Ejecución en dos terminales

En la **terminal 1**, desde la raíz del material:

```bash
python servicio/servicio_minimo.py
```

Comprueba que el servicio responde:

```bash
curl -i http://localhost:5000/api/salud
curl -i http://localhost:5000/api/activos
```

En la **terminal 2**, con el mismo entorno virtual activado:

```bash
python cliente/main.py
```

El menú ya funciona. Mientras una función no esté implementada, el programa mostrará un mensaje de **funcionalidad pendiente** y volverá al menú sin cerrarse.

## 6. Exploración del contrato con curl

Registra un incidente de prueba:

```bash
curl -i -X POST http://localhost:5000/api/incidentes \
  -H "Content-Type: application/json" \
  -d '{"activo_id":1,"descripcion":"Puerto 23 abierto","severidad":"alta"}'
```

Resuelve el incidente cuyo ID haya devuelto el servicio; sustituye `1` si corresponde:

```bash
curl -i -X PUT http://localhost:5000/api/incidentes/1/resolucion \
  -H "Content-Type: application/json" \
  -d '{"accion_tomada":"Se cerró el puerto"}'
```

Repite el último comando y observa el código `409 Conflict`.

## 7. Pruebas mínimas del cliente terminado

1. Listar activos: resultado correcto y respuesta `200` verificada con curl.
2. Registrar un incidente válido: respuesta `201`.
3. Registrar con `activo_id = 999`: error `404` controlado.
4. Resolver un incidente abierto: respuesta `200`.
5. Resolverlo nuevamente: error `409` controlado.
6. Detener el servicio y elegir cualquier opción: mensaje de conexión sin rastreo de pila.

## 8. Reinicio de los datos

Detén el servicio y elimina el archivo `servicio/bitacora.sqlite`. Al arrancarlo nuevamente se creará una base limpia con el activo inicial. Ese archivo es local y está excluido de Git.

## 9. Trabajo con Git

Crea una nueva carpeta para esta práctica dentro de tu repositorio de portafolio de evidencias y coloca ahí el material. Conserva el servicio sin modificaciones como infraestructura proporcionada y realiza commits separados para la estructura inicial, cada funcionalidad del cliente, las pruebas y el README final. No subas el entorno virtual, la base SQLite ni datos sensibles.
