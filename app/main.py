from fastapi import FastAPI
from app.routers import users, auth
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(auth.router, tags=["Auth"])

@app.get("/")
def read_root():
    return {"message": "API running!"}
