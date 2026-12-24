## Its now or never

- Ever since lst year bs4 must be learnt now:
  Main modules:
- Requests
- BeautifulSoup

# INTRODUCTION TO WEB SCRAPING

- its an automated process used to extract data from websites instead of the manual copy and paste which is repetitive and slow

## reasons to scrape

- marketing and competitor analysis - scrape for prices and customer reviews
- financial data collection such as that for stocks
- social media monitoring - track trending topics and customer sentiments and financial reports
- SEO tracking - {Search Engine Optimization} - to find out where your website ranks on search engines for specific keywords
- Reasearch and ML - to train ml models

## techniques

- manual extraction - copy-paste by hand,very slow
- Automated extraction -
  html parsing -- from raw html of static pages
  DOM parsing -- interact with DOM to extract dynamic content
  API access -- if available,preffered over scraping
  Headless browser eg selenium -- allows user like interaction form javascript heavy site

## popular tools for web scraping

- beautifulsoup -- begginer friendly to parse html and xml using tags and classes
- requests- send http requests to websites and fetch html content
- scrapy - advanced tool for scraping with features like request handling and storage of data
- selenium -- a web automation tool that can control a browser like a real user,very useful for heavy sites
- playwright - newer alternative to selenium,supporting modrn web browsers and better performance for dynamic content

## added

## what is web scraping?

Its the process of extracting data from websites automatically,python offers powerful libraries such as:// its will eliminate the need for manual copy and paste

> it could be even easier for you to extract the webpage in a ctf

- BeautifulSoup
- Scrapy
- Selenium

- Requests Module
  use requests module to make requests to specific urls
- options

1. .status_code -- return the request status code
2. .content.decode() -- return the requests data which is decoded

## how to parse data from http responses with beautifulsoup

first fetch the raw html response then parse it into clean readable structure

1. .preffity() will format the html into nicely read format
2. html.parser is the inbuilt parser that will organize the html into searchable object

The next step is to identify the information we want.
Mostly wrapped in _<div class="article--viewer_content>_
You can extract info like: text,links or images

## requ

# requests modules

it allows you to easily send http requests such as:

- GET
- PUT
- DELETE
- POST
- PATCH
- HEAD
  can work with REST api and is really good for web scraping

# why we need it?

1. make it easy to make http requests such as GET,POST,PUT,DELETE
2. manage sessions and authentication,handles sessions,cookies,headers // bruteforce logins
3. ideal for REST apis and test restful services
   can work with REST api and is really good for web sraping
4. supports all http methods
5. custom built-in ssl and error handling

syntax

```py

requests.get(url,params={key,value},**kwargs)

params - dictionary to be sent in query string for GET requests

**kwargs - additional arguments such as headers,cookies,ssl,timeout,proxies,
```

## http methods

GET - retrieve info from the server
POST - send data to the server to create or update a resource
PUT - replace the target resource with a new one
DELETE - delete the specified resource
HEAD - retrieve headers only not body
PATCH - apply partial modifications to a resource

## response methods

methods in requests are:

- response.headers
- response.encoding
- response.elapsed
- response.close()
- response.cookies
- response.content
- response.history
- response.is_permanent_redirect
- response.links() - return header links
- response.json() - will return if the result was json,if not i will raise an error

## authentication in python requests

use the simple module _HTTPBasicAuth_
