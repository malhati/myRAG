from fastapi import FastAPI, APIRouter
import os


base_router = APIRouter(
    prefix="/api/v1",
)


@base_router.get("/welcome")
def welcome():
    return {"message": "Hello world!!"}


app_name = os.getenv("APP_NAME")
app_version = os.getenv("APP_VERSION")


@base_router.get("/")
def test():
    return {"api-name": app_name, "api-version": app_version, "message": "Successful"}
