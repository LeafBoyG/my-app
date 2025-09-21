import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # A secret key for signing session cookies and other security-related needs
    SECRET_KEY = os.environ.get('SECRET_KEY')
    # A secret key for signing JWTs
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY')
    # The connection string for your PostgreSQL database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    # Disables a feature that signals the application every time a change is about to be made in the database
    SQLALCHEMY_TRACK_MODIFICATIONS = False