## format

how to import

```python

from bs4 import BeautifulSoup

soup = BeautifulSoup(html_doc,"html.parser")

```

- its user friendly and canparse both html and xml
  You can parse with:
- lxml
- htm5lib
- html.parser
  // you can choose the best for your task

## navigating the parse tree

this allows you navigate the parse structure with attributes like:
.parent,.children,.siblings
