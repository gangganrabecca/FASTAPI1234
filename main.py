from fastapi import FastAPI
from routes.hello_routes import router as hello_router

app = FastAPI()

# include our routes
app.include_router(hello_router)

@app.get("/")
def root():
    return {"message": "FastAPI is running 🚀"}
