from fastapi import FastAPI, UploadFile, File, Form, HTTPException
import boto3
from botocore.exceptions import ClientError
from datetime import datetime
import uuid

app = FastAPI()

# CONFIGURACIÓN S3
BUCKET_NAME = "ana-final-fastapi-images"

s3 = boto3.client(
    "s3",
    region_name="us-east-2"
)

# ENDPOINT POST
@app.post("/upload-image")
async def upload_image(
    username: str = Form(...),
    image: UploadFile = File(...)
):

    # VALIDAR FORMATOS
    allowed_extensions = ["image/png", "image/jpeg"]

    if image.content_type not in allowed_extensions:
        raise HTTPException(
            status_code=415,
            detail="Formato inválido. Solo PNG y JPG/JPEG."
        )

    # GENERAR NOMBRE ÚNICO
    file_extension = image.filename.split(".")[-1]
    unique_filename = f"{uuid.uuid4()}.{file_extension}"

    # RUTA EN S3
    s3_path = f"{username}/{unique_filename}"

    try:

        # SUBIR ARCHIVO
        s3.upload_fileobj(
            image.file,
            BUCKET_NAME,
            s3_path,
            ExtraArgs={
                "ContentType": image.content_type
            }
        )

        return {
            "message": "Imagen subida correctamente",
            "username": username,
            "image_name": unique_filename
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# ENDPOINT GET
@app.get("/get-image")
def get_image(username: str, image_name: str):

    s3_path = f"{username}/{image_name}"

    try:

        # VALIDAR EXISTENCIA
        response = s3.head_object(
            Bucket=BUCKET_NAME,
            Key=s3_path
        )

        # FECHA DE SUBIDA
        upload_date = response["LastModified"]

        # URL PÚBLICA
        image_url = f"https://{BUCKET_NAME}.s3.amazonaws.com/{s3_path}"

        return {
            "message": "Imagen encontrada",
            "username": username,
            "image_name": image_name,
            "upload_date": str(upload_date),
            "url": image_url
        }

    except ClientError:
        raise HTTPException(
            status_code=404,
            detail="El usuario o la imagen no existen."
        )