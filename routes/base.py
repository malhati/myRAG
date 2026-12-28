from fastapi import FastAPI, APIRouter

base_router = APIRouter()


@base_router.get("/welcome")
def welcome():
    return {"message": "Hello world!!"}


@base_router.get("/")
def test():
    return {"message": "Successful"}
