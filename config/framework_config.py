from dataclasses import dataclass

#Constants - framework-wide values
BASE_URL: str = "https://www.google.com"
BROWSER: str = "chrome"
HEADLESS: bool = False
EXPLICIT_WAIT: int = 30
MAX_RETRY: int = 3

# Test Credentials
ADMIN_USERNAME: str = "admin"
ADMIN_PASSWORD: str = "password"