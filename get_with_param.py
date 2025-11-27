import requests
url = "https://jsonplaceholder.typicode.com/comments"
payload={'postId':1}
r=requests.get(url,params=payload)
print("status code:",r.status_code)
print("URL:",r.url)
print("text:",r.json()[0])