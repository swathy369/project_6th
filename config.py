import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Secret key for sessions & security
    SECRET_KEY = "website-main-project-secret-key"

    # Database configuration
    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + os.path.join(BASE_DIR, "website_main_project.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
