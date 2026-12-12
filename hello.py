import requests

requests = requests.get("https://www.youtube.com/watch?v=ygXn5nV5qFc")
print(requests.status_code)