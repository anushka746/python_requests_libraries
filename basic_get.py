import requests
url="https://jsonplaceholder.typicode.com/posts/1"
r=requests.get(url)
print("status code:",r.status_code)
print("Response Body:",r.json())