import requests

url = "http://hacker.com"

resp = requests.get(url)

print(
    f"The response headers are: \n\n {resp.headers} \n\n And the status code is: \n\n`` {resp.status_code}`` \n\n And the content \n\n {resp.content.decode()} "
)
