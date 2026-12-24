from bs4 import BeautifulSoup

with open("scrape.html", "r") as f:
    content = f.read()
    # print(content)
    soup = BeautifulSoup(content, "html.parser")
    links = soup.find_all("img")
    for link in links:
        with open("links.txt", "w") as file:
            for link in links:
                file.write(str(link) + "\n\n\n")
        # print(link)

    # print(links)
