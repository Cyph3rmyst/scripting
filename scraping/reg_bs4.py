import re

from bs4 import BeautifulSoup

with open("index.html", "r") as file:
    soup = BeautifulSoup(file, "html.parser")
    patt = re.compile(r"password(\w*)")
    check = patt.findall(str(soup))
    print(check)
