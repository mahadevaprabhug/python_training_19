"""
Get website data and print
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

