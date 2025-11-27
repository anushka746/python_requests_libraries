import requests
url="https://httpbin.org/post"
data={
    "username": "anushka",
    "email": "example@gmail.com",
    "role": "student"

}
r=requests.post(url,json=data)
print("status code:",r.status_code)
print("response:",r.json())
