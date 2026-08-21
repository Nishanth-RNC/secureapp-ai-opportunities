from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.middleware import RateLimitMiddleware


def create_test_app(max_requests=2):

    app = FastAPI()

    app.add_middleware(
        RateLimitMiddleware,
        max_requests=max_requests,
        window_seconds=60,
    )

    @app.get("/test")
    async def test_endpoint():
        return {"message": "success"}

    return app


def test_normal_request():

    app = create_test_app(max_requests=2)

    client = TestClient(app)

    response = client.get("/test")

    assert response.status_code == 200
    assert response.json()["message"] == "success"


def test_rate_limit():

    app = create_test_app(max_requests=2)

    client = TestClient(app)

    response1 = client.get("/test")
    response2 = client.get("/test")
    response3 = client.get("/test")

    assert response1.status_code == 200
    assert response2.status_code == 200
    assert response3.status_code == 429


def test_rate_limit_error_message():

    app = create_test_app(max_requests=1)

    client = TestClient(app)

    client.get("/test")

    response = client.get("/test")

    assert response.status_code == 429
    assert response.json()["error"] == "rate_limit_exceeded"