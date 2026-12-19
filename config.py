class Config:
<<<<<<< HEAD
    DEBUG = False
    SECRET_KEY = __import__("os").environ.get("SECRET_KEY", "dev-only-change-me")
=======
    DEBUG = True
    SECRET_KEY = "agrismart-secret"
>>>>>>> 7ee6764fc9bbb429936f85749bf37cba9a69c22c
    UPLOAD_FOLDER = "uploads"
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
