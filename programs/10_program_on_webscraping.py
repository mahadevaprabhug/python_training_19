"""
program on webscraping using BeautifulSoup library
https://pypi.org/project/beautifulsoup4/

requests:
https://pypi.org/project/requests/
"""

"""
Requirement:
1. Get 1st script tag and its attributes
2. Get title tag content
3. Get top-menu items
4. Get all paragraphs
5. Get all links/url 
"""

print("Get website data and print")
print("-"*20)
# ---------------

import requests

website_response = requests.get("http://www.python.org/")
website_content = website_response.text
print(website_content)

print("#"*40, end="\n\n")
############################

print("Create object of beautifulsoup class with website_content")
print("-"*20)
# ---------------

from bs4 import BeautifulSoup
soup = BeautifulSoup(website_content, "html.parser")
print(soup)

print("#"*40, end="\n\n")
############################

print("Entire webpage content ")
print("-"*20)
# ---------------

webpage_content = soup.get_text()
print(webpage_content)

print("#"*40, end="\n\n")
############################

print("1st script tag:1-way")
print("-"*20)
# ---------------

print(soup.script) # 1st occurance oif script gat on entire website

print("#"*40, end="\n\n")
############################

print("1st script tag:2-way")
print("-"*20)
# ---------------

print(soup.head.script) # 1st occurance oif script gat on entire website
# <script data-domain="python.org" defer="" src="https://analytics.python.org/js/script.outbound-links.js"></script>

print("#"*40, end="\n\n")
############################

print("1st script attributes")
print("-"*20)
# ---------------

script_tag = soup.head.script
sct = script_tag.attrs
print(sct) # 1st occurance oif script gat on entire website
# <script data-domain="python.org" defer="" src="https://analytics.python.org/js/script.outbound-links.js"></script>

print("#"*40, end="\n\n")
############################

print("Title tag ")
print("-"*20)
# ---------------

print(soup.title)
# <title>Welcome to Python.org</title>

print("#"*40, end="\n\n")
############################


print("Title tag text ")
print("-"*20)
# ---------------

title_tag_text = soup.title.text
print(title_tag_text)
# <title>Welcome to Python.org</title>

print("#"*40, end="\n\n")
############################

print("Getting top menu: VERSION-1")
print("-"*20)
# ---------------

top_menu_tag = soup.body.div
print(top_menu_tag)

print("#"*40, end="\n\n")
############################

print("Getting top menu: VERSION-2")
print("-"*20)
# ---------------

top_menu_tag = top_menu_tag.find(id="top")
print(top_menu_tag)

print("#"*40, end="\n\n")
############################

print("Getting top menu: VERSION-3")
print("-"*20)
# ---------------

top_menu_tag = top_menu_tag.ul
print(top_menu_tag)

print("#"*40, end="\n\n")
############################

print("Getting top menu: VERSION-4")
print("-"*20)
# ---------------

top_menu_tag = top_menu_tag.find_all('a')
print(top_menu_tag)

print("#"*40, end="\n\n")
############################

print("Getting top menu: FINAL")
print("-"*20)
# ---------------

top_menu_items = [each_tag.text     for each_tag in top_menu_tag]
print(top_menu_items)

print("#"*40, end="\n\n")
############################

print("Get all paragraphs: Version-1")
print("-"*20)
# ---------------

all_paragraph_tags = soup.find_all('p')
print(all_paragraph_tags)

print("#"*40, end="\n\n")
############################

print("Get all paragraphs: FINAL")
print("-"*20)
# ---------------

all_paragraphs = [each_p_tag.text for each_p_tag in all_paragraph_tags]
print(all_paragraphs)

print("#"*40, end="\n\n")
############################

print("Get all 'a' tag: Version-1")
print("-"*20)
# ---------------

all_anchor_tags = soup.find_all('a')
print(all_anchor_tags)

print("#"*40, end="\n\n")
############################

print("Get all 'a' tag: Version-2")
print("Get all 'href' attribute values from each 'a' tag")
print("-"*20)
# ---------------

all_urls = [each_a_tag.get('href') for each_a_tag in all_anchor_tags]
print(all_urls)

print("#"*40, end="\n\n")
############################

print("Get all 'a' tag: FINAL")
print("Filter urls starting with 'http'")
print("-"*20)
# ---------------

all_urls = [each_url   for each_url in all_urls   if each_url.startswith('http')]
print(all_urls)

print("#"*40, end="\n\n")
############################

print("Making Dictionary")
print("-"*20)
# ---------------

my_dictionary = {
"script_tag": sct,
"title_tag_text": title_tag_text,
"top_menu_items": top_menu_items,
"all_paragraphs": all_paragraphs,
"all_urls": all_urls
}

print(my_dictionary)

print("#"*40, end="\n\n")
############################

print("Writing to web_scraping_report.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="web_scraping_report.json", mode="w")

import json
json.dump(my_dictionary, my_json_file_handle)

my_json_file_handle.close()

print("Created 'web_scraping_report.json' file. Please check")

print("#"*40, end="\n\n")
############################
