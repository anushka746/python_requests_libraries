import requests
url="https://httpbin.org/headers"
header={
    "User-Agent":"learningrequests/1.0",
    "Accept":"application/json"

}

r=requests.get(url,params=header)
print("status code:",r.status_code)
print("headers sent:",r.headers)
print("response:",r.json())