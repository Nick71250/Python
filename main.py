import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/Khabib_Nurmagomedov"
header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=header)
print(response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print(soup.title)


# with open("index_2.html", "w", encoding="utf-8") as f:
#     f.write(content.text)

# with open("index.html", "r", encoding="utf-8") as f:
#     contents = f.read()
#     print(contents)
