from bs4 import BeautifulSoup
import requests
import json

url = 'https://catalogue.uottawa.ca/en/programs/'

page = requests.get(url)
soup = BeautifulSoup(page.text, features = "html.parser")

# Inspect the page to look at the HTML of the page - find the href for the elements you are looking for
courses = soup.find_all('span',class_="title")

course_names=[]
for i in courses:
    course_names.append(i.get_text(strip=True))


with open("programs.json","w",encoding="utf-8") as f:
    json.dump(course_names, f, ensure_ascii=False, indent=2)
