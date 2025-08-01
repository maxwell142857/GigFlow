import os
class Config:
    ARGYLE_SANDBOX_URL = "https://api-sandbox.argyle.com"
    TIMEOUT = 5
    ARGYLE_USER = os.getenv("ARGYLE_USER")
    ARGYLE_PASSWORD = os.getenv("ARGYLE_PASSWORD")
