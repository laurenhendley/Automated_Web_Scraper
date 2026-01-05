from bs4 import BeautifulSoup
import requests
import json
import re


### TO GET THE COURSES INTO THE course_options.json FILE

base = "https://catalogue.uottawa.ca"
courses = []

with open("courses.json", "r", encoding="utf-8") as f:
    programs = json.load(f)

for sub_url in programs:
    full_url = base + sub_url

    print(f"Scraping {full_url}...")

    response = requests.get(full_url)
    soup = BeautifulSoup(response.text, "html.parser")
    course_blocks = soup.find_all("h3", class_="courseblocktitle noindent")

    for course in course_blocks:
        text = course.text.strip()
        match = re.match(r"([A-Z]{3}\s?\d{4})\s+(.*)",text)
        if match:
            course_code = match.group(1).replace(" ", "").replace("\xa0", "")
            course_name = match.group(2)
            course_name = re.sub(r"\s*\(.*?(crédits|units)\)$","",course_name).strip()
            courses.append({"code": course_code, "name": course_name})

with open("all_courses.json", "w", encoding="utf-8") as f:
    json.dump(courses, f, ensure_ascii=False, indent=2)


        
    









'''
USED TO GET courses.json FILE


url = 'https://catalogue.uottawa.ca/en/courses/'

page = requests.get(url)
soup = BeautifulSoup(page.text, features = "html.parser")

# Inspect the page to look at the HTML of the page - find the href for the elements you are looking for
courses = soup.find_all('a', href = True)

course_links = []
for course in courses:
    if(course["href"].startswith("/en/courses/")):
        course_links.append(course)

clean = []
for course in course_links[1:-1]:
    course_name = course.text.strip()
    if("(" in course_name and ")" in course_name):
        course_name = course_name[:course_name.rfind("(")].strip()
    clean.append((course_name, course["href"]))

all_courses = []
for name, link in clean:
    all_courses.append(link)

with open("courses.json","w",encoding="utf-8") as f:
    json.dump(all_courses, f, ensure_ascii=False, indent=2)'''
