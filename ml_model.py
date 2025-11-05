import os

from dotenv import load_dotenv
from api import SkyPortal

load_dotenv()

skyportal_url = os.getenv("SKYPORTAL_URL")
skyportal_api_key = os.getenv("SKYPORTAL_API_KEY")

if __name__ == '__main__':
    skyportal = SkyPortal(instance=skyportal_url, token=skyportal_api_key)
    source = skyportal.get_source("SOURCE_ID_HERE")
    print(source)