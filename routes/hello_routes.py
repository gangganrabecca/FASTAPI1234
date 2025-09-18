from fastapi import APIRouter
from controllers.hello_controller import get_hello_message

router = APIRouter(
    prefix="/hello",
    tags=["Hello"]
)

@router.get("/")
def hello():
    return get_hello_message()
