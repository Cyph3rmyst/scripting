# you can use methods like "find_all()" to extract multiple contents

from bs4 import BeautifulSoup

with open("index.html", "r") as file:
    soup = BeautifulSoup(file, "html.parser")

    tags = soup.find_all("form")
    print(tags)
    # for i in tags:
    # print(f"{i} \n")
