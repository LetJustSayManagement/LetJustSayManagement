import requests
import json
url = "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"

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




