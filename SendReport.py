import requests
import json
url = "https://discord.com/api/webhooks/1579606517802602516/-3M5CoO5s-8hCYMMKFhLxTplQb33QvYJfN3j59x4ts6xAld1A-bkwDGek12p1jFQzNK5"

def SendReport(filename):
  with open(filename,"rb") as f:
        files = {
        "file": (filename, f, "application/json")
        }
        data={
        "content":"ASM Scan Report"
        }
        res = requests.post(url, data = data, files = files)
        print(res.status_code)
        print(res.text)




