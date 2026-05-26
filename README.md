# Final Sistemas Operativos - Punto 2

Desarrollo y despliegue de una aplicación FastAPI en una instancia EC2 utilizando Amazon S3 para almacenamiento de imágenes.

---

# Integrante

- Ana Sofía Henao

---

# Descripción del proyecto

Se desarrolló una aplicación utilizando FastAPI que permite:

- Subir imágenes JPG y PNG.
- Validar formatos permitidos.
- Almacenar imágenes en un bucket S3 organizadas por usuario.
- Consultar imágenes almacenadas.
- Obtener la fecha de almacenamiento desde los metadatos de S3.
- Retornar una URL pública de acceso a la imagen.
- Desplegar la aplicación en una instancia EC2 pública.
- Ejecutar la aplicación como servicio utilizando systemd.

---

# Tecnologías utilizadas

- FastAPI
- Python
- AWS EC2
- AWS S3
- boto3
- Uvicorn
- Ubuntu Server
- systemd

---

# Estructura del proyecto

```bash
final-so-punto2-fastapi-s3-ec2/
│
├── main.py
├── requirements.txt
├── fastapi.service
└── README.md
```

---

# Configuración local

## Crear entorno virtual

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## Ejecutar aplicación

```bash
uvicorn main:app --reload
```

---

# Endpoints desarrollados

## POST /upload-image

Permite subir una imagen al bucket S3.

### Parámetros

- username
- image

### Validaciones

Solo se permiten:

- PNG
- JPG/JPEG

### Respuesta exitosa

```json
{
    "message": "Imagen subida correctamente",
    "username": "ana",
    "image_name": "imagen.png"
}
```

---

## GET /get-image

Permite consultar una imagen almacenada.

### Parámetros

- username
- image_name

### Respuesta exitosa

```json
{
    "message": "Imagen encontrada",
    "username": "ana",
    "image_name": "imagen.png",
    "upload_date": "2026-05-26",
    "url": "https://..."
}
```

---

# Bucket S3

Las imágenes son almacenadas en Amazon S3 utilizando la siguiente estructura:

```bash
usuario/nombre-imagen
```

### Ejemplo

```bash
ana/foto.png
```

---

# Despliegue en EC2

Se creó una instancia Ubuntu Server 24.04 LTS en Amazon EC2.

## Configuración utilizada

- Tipo de instancia: t2.micro
- Puerto 22 habilitado (SSH)
- Puerto 80 habilitado (HTTP)
- Puerto 8000 habilitado (FastAPI)

---

# Ejecución pública

La aplicación se ejecutó utilizando:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

---

## Acceso Swagger

```bash
http://18.223.160.145:8000/docs
```

---

# Comandos systemd utilizados

```bash
sudo systemctl daemon-reload

sudo systemctl enable fastapi

sudo systemctl start fastapi

sudo systemctl status fastapi
```

---

# Evidencias

Las capturas de pantalla del proceso realizado incluyen:

- Configuración local.
- Swagger local.
- Validaciones.
- Bucket S3.
- Creación EC2.
- Configuración Security Group.
- Conexión SSH.
- Configuración AWS CLI.
- Swagger público.
- Ejecución de endpoints.
- Configuración systemd.

---

# Link del chat utilizado

https://chatgpt.com/share/6a159a51-3304-83e9-a3a5-c134fb164ec0

---

# Resultado esperado

- Aplicación FastAPI funcionando correctamente.
- Validación de formatos de imagen.
- Imágenes almacenadas en Amazon S3.
- Consulta correcta de imágenes.
- Swagger accesible públicamente.
- Aplicación desplegada en EC2.
- Servicio ejecutándose automáticamente con systemd.
- Proyecto almacenado en GitHub con todas las evidencias.

