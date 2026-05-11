import urllib.parse
import re

url = "AMC Engineering College Bangalore"
encoded = urllib.parse.quote_plus(url)

print(encoded)

text = "Where is AMC Engineering College Bangalore"
match = re.search("where is (.*)", text.lower())
print(match.group(1))
