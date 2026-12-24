import requests
from bs4 import BeautifulSoup

with open("extract.txt", "r") as file:
    soup = BeautifulSoup(file, "html.parser")

    content = soup.find("div", class_="article--viewer_content")
    if content:
        for para in content.find_all("p"):
            print(para.text.strip())
    else:
        print("No article content found")
