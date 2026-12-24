from bs4 import BeautifulSoup

with open("index.html", "r") as file:
    soup = BeautifulSoup(file, "html.parser")
    test = soup.find("title")
    print(test.text)


"""
   content = soup.title
    # you could replace it with: head,body,link,title
    with open("dvwaTitle.txt", "w") as f:
        f.write(str(content))

"""
