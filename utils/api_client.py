import requests

from utils.logger import logger


class APIClient:

    def __init__(self, base_url):

        self.base_url = base_url

        self.session = requests.Session()

        self.timeout = 10

    def get(self, endpoint):

        url = f"{self.base_url}{endpoint}"

        logger.info(f"Sending GET request: {url}")

        response = self.session.get(
            url,
            timeout=self.timeout
        )

        logger.info(f"GET response status: {response.status_code}")

        return response

    def post(self, endpoint, payload):

        url = f"{self.base_url}{endpoint}"

        logger.info(f"Sending POST request: {url}")

        response = self.session.post(
            url,
            json=payload,
            timeout=self.timeout
        )

        logger.info(f"POST response status: {response.status_code}")

        return response

    def put(self, endpoint, payload):

        url = f"{self.base_url}{endpoint}"

        logger.info(f"Sending PUT request: {url}")

        response = self.session.put(
            url,
            json=payload,
            timeout=self.timeout
        )

        logger.info(f"PUT response status: {response.status_code}")

        return response

    def delete(self, endpoint):

        url = f"{self.base_url}{endpoint}"

        logger.info(f"Sending DELETE request: {url}")

        response = self.session.delete(
            url,
            timeout=self.timeout
        )

        logger.info(f"DELETE response status: {response.status_code}")

        return response