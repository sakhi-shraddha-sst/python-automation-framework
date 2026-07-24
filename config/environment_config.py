import os
from enum import Enum

class Environment(Enum):
    DEV = "dev"
    QA = "qa"
    STAGING = "staging"
    PROD = "prod"


class Browser(Enum):
    CHROME = "chrome"
    FIREFOX = "firefox"
    SAFARI = "safari"


CURRENT_ENV: Environment = Environment(
    os.getenv("ENV", "staging")
)

CURRENT_BROWSER: Browser =  Browser(
    os.getenv("BROWSER", "chrome")
)

def get_base_url() -> str:
    match CURRENT_ENV:
        case Environment.DEV:
            return "https://dev.myqaacademy.com"
        case Environment.QA:
            return "https://qa.myqaacademy.com"
        case Environment.STAGING:
            return "https://staging.myqaacademy.com"
        case Environment.PROD:
            return "https://prod.myqaacademy.com"


def get_browser_name() -> str:
    return CURRENT_BROWSER.value

def is_headless() -> bool:
    return CURRENT_ENV != Environment.DEV


if __name__ == "__main__":
    print(f"Environment     : {CURRENT_ENV.value}")
    print(f"Base URL        : {get_base_url()}")
    print(f"Browser         : {get_browser_name()}")
    print(f"Headless         : {is_headless()}")

    