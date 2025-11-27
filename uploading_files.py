import requests
url="https://httpbin.org/post"
try:
    with open("random_image.png","rb") as f:
        file={"file":f}
        r=requests.post(url,file=file,timeout=3)
        print("status code:",r.status_code)
        print("Response Body:",r.json())
except requests.exceptions.HTTPError:
    print("Server returned an error!")
except requests.exceptions.Timeout:
    print("Server is too slow!")
except requests.exceptions.RequestException:
    print("Network problem or something else went wrong")
