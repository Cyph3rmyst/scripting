"""This is not for authentication"""

import requests

url ="http://hacker.com/dvwa/login.php/post"

payload = {"username":"admin","password":"password"}

resp = requests.post(url,payload)

#print(resp.text)
print(f"{resp.status_code} and  {resp.headers}")