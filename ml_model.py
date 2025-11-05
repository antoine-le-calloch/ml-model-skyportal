import os

from dotenv import load_dotenv
from api import SkyPortal
from utils import log

load_dotenv()

skyportal_url = os.getenv("SKYPORTAL_URL")
skyportal_api_key = os.getenv("SKYPORTAL_API_KEY")

skyportal = SkyPortal(instance=skyportal_url, token=skyportal_api_key)


def run_model():
    source = skyportal.get_source("SOURCE_ID_HERE")
    print(source)


if __name__ == '__main__':
    try:
        run_model()
    except Exception as e:
        log(e)