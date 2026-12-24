import requests
from bs4 import BeautifulSoup

url = "http://hacker.com"

# make a get request

resp = requests.get(url)

soup = BeautifulSoup(resp.content, "html.parser")

content = soup.prettify()

with open("extract.txt", "w") as file:
    doc = file.write(content)
