from sqlmodel import SQLModel   
from app.core.database import engine
from app.models.user import User

def init_db():
    print("Creating tables in the database...")
    SQLModel.metadata.create_all(engine)
    print("Tables created successfully!")

if __name__ == "__main__":
    init_db()