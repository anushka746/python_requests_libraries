import requests
url="https://source.unsplash.com/random/400x400"

r=requests.get(url)
with open('random_image.png','wb') as f:
    f.write(r.content)
print("downloaded image successfully")
