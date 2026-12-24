"""Use this to obtain the head and body text"""

from bs4 import BeautifulSoup

with open("index.html", "r") as file:
    soup = BeautifulSoup(file, "html.parser")
    head = soup.head
    body = soup.body
    with open("loot.txt", "w") as f:
        f.write("This is the head:... \n")
        f.write(str(head.text))
        f.write("This is the body:... \n")
        f.write(str(body.text))
    # print(head.text)
