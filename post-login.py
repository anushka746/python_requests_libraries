import requests
url="https://reqres.in/api/login"
data1={
    
   


      "email": "eve.holt@reqres.in",
    "password": "cityslicka"
    

}
r=requests.post(url,json=data1)
print("status code:",r.status_code)
print("response:",r.json())