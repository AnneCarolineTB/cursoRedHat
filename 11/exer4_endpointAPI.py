
import json
import requests
from random import randint


def main():
    url = f"http://localhost:5000/numbers?number={randint(1, 10)}"
    print(f"sending request {url} ...")
    response = requests.get(url)
    if response.status_code == 200:
        data = json.loads(response.content.decode())
        print(data["data"])
    else:
        print("response status:", response.status_code)


if __name__ == "__main__":
    main()