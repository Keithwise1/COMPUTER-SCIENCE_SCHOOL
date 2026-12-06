import requests
import xml.etree.ElementTree as ET

app_id = 'U5HXGG-79KT69H58Q'
question = input("Question: ")

url = "http://api.wolframalpha.com/v2/query"
params = {
    "input": question,
    "appid": app_id,
    "format": "plaintext"
}

res = requests.get(url, params=params)

# Parse XML manually
root = ET.fromstring(res.content)
pods = root.findall(".//pod")

# Print the first relevant pod answer
for pod in pods:
    if pod.attrib.get("title", "").lower() in ["result", "definition", "exact result", "decimal approximation"]:
        subpod = pod.find("subpod")
        print("Answer:", subpod.find("plaintext").text)
        break
else:
    print("Sorry, I couldn't find an answer.")
