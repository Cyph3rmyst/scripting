from bs4 import BeautifulSoup

with open("scrape.html", "r") as file:
    soup = BeautifulSoup(file, "html.parser")

    container = soup.find("div", class_="container")
    print("Parent tag:", container.parent.name)
