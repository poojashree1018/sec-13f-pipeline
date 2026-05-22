from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Read DB URL from .env
DATABASE_URL = os.getenv("DB_URL")

# Create database engine
engine = create_engine(DATABASE_URL)

# Create session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for models
Base = declarative_base()

# Test connection
try:
    connection = engine.connect()
    print("Database connected successfully!")
    connection.close()

except Exception as e:
    print("Connection failed!")
    print(e)