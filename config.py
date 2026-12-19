class Config:
    DEBUG = False
    SECRET_KEY = __import__("os").environ.get("SECRET_KEY", "dev-only-change-me")
    UPLOAD_FOLDER = "uploads"
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
