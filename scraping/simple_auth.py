import requests
from requests.auth import HTTPBasicAuth


url = " http://hacker.com/dvwa/vulnerabilities/brute/"
# http://hacker.com/dvwa/login.php
# http://hacker.com/dvwa/vulnerabilities/brute/
resp = requests.get(url)

auth = HTTPBasicAuth("admin","password")

print(resp.status_code)