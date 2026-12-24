import requests

url = "http://hacker.com"
resp = requests.get(url)

print(
    f"The response code is : \n `{resp.status_code}` and the http request content is: \n  {resp.content.decode()}"
)
