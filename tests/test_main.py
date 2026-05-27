from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Image Service Running"
    }


def test_upload_image():

    test_file_content = b"fake image content"

    response = client.post(
        "/upload",
        files={
            "file": ("test.png", test_file_content, "image/png")
        },
        data={
            "uploaded_by": "ishaan",
            "image_type": "png"
        }
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["message"] == "Image uploaded successfully"

    assert "image_id" in response_data

    assert "metadata" in response_data


def test_list_images():

    response = client.get("/images")

    assert response.status_code == 200

    response_data = response.json()

    assert "count" in response_data

    assert "images" in response_data

    assert isinstance(response_data["images"], list)


def test_filter_images_by_user():

    response = client.get(
        "/images?uploaded_by=ishaan"
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "images" in response_data

    for image in response_data["images"]:
        assert image["uploaded_by"] == "ishaan"


def test_filter_images_by_type():

    response = client.get(
        "/images?image_type=png"
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "images" in response_data

    for image in response_data["images"]:
        assert image["image_type"] == "png"


def test_view_nonexistent_image():

    response = client.get(
        "/images/nonexistent-id"
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["message"] == "Image not found"


def test_delete_nonexistent_image():

    response = client.delete(
        "/images/nonexistent-id"
    )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["message"] == "Image not found"