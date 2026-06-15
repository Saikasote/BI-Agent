import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Force load the .env file explicitly
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

# Get DB config from environment
DB_URL = os.getenv("DATABASE_URL")

print(f"DEBUG: Loading DB_URL: {DB_URL}") # This will tell us if it's reading anything

if not DB_URL:
    raise ValueError("DATABASE_URL is not set in your .env file!")

# Create the engine
engine = create_engine(DB_URL)

def get_db_engine():
    return engine

if __name__ == "__main__":
    try:
        connection = engine.connect()
        print("Successfully connected!")
        connection.close()
    except Exception as e:
        print(f"Error: {e}")