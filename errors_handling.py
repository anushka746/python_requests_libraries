import requests
url=requests.get("https://httpbin.org/status/404", timeout=3)
try:
    r=requests.get(url)
    r.raise_for_status()
    print("No Errors")
except requests.exceptions.HTTPError:
    print("Server returned an error!")
except requests.exceptions.Timeout:
    print("Server is too slow!")
except requests.exceptions.RequestException:
    print("Network problem or something else went wrong")