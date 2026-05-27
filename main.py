from fastapi import FastAPI, UploadFile, File, Form
from services.storage_service import upload_file, generate_download_url, delete_file
from services.metadata_service import save_image_metadata, get_all_images, filter_images, get_image_by_id, delete_image_metadata

import uuid

app = FastAPI()


@app.get("/")
def health_check():
    return {"message": "Image Service Running"}


@app.get("/images")
def list_images(
    uploaded_by: str = None,
    image_type: str = None
):
    images = filter_images(
        uploaded_by=uploaded_by,
        image_type=image_type
    )

    return {
        "count": len(images),
        "images": images
    }


@app.post("/upload")
async def upload_image(
    file: UploadFile = File(...),
    uploaded_by: str = Form(...),
    image_type: str = Form(...)
):
    image_id = str(uuid.uuid4())

    filename = f"{image_id}_{file.filename}"

    s3_path = upload_file(
        file.file,
        filename
    )

    metadata = {
        "image_id": image_id,
        "original_filename": file.filename,
        "stored_filename": filename,
        "uploaded_by": uploaded_by,
        "image_type": image_type,
        "s3_path": s3_path
    }

    save_image_metadata(metadata)

    return {
        "message": "Image uploaded successfully",
        "image_id": image_id,
        "metadata": metadata
    }

@app.get("/images/{image_id}")
def view_image(image_id: str):

    image = get_image_by_id(image_id)

    if not image:
        return {
            "message": "Image not found"
        }

    download_url = generate_download_url(
        image["stored_filename"]
    )

    return {
        "image_id": image_id,
        "download_url": download_url,
        "metadata": image
    }

@app.delete("/images/{image_id}")
def delete_image(image_id: str):

    image = get_image_by_id(image_id)

    if not image:
        return {
            "message": "Image not found"
        }

    delete_file(
        image["stored_filename"]
    )

    delete_image_metadata(image_id)

    return {
        "message": "Image deleted successfully",
        "image_id": image_id
    }