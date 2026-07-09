import urllib.request

url = 'http://127.0.0.1:8000/api/weather?city=London'
try:
    with urllib.request.urlopen(url, timeout=5) as response:
        print(response.status)
        print(response.read().decode('utf-8'))
except Exception as e:
    print(type(e).__name__, e)