import webbrowser
import time
import urllib.parse

with open("links.txt") as f:
    sites = [line.strip() for line in f]

for site in sites:
    query = urllib.parse.quote(site)
    search_url = f"https://yandex.ru/search/?text={query}"

    #time.sleep(0.1)
    #webbrowser.open_new_tab(search_url)

    webbrowser.open_new_tab(site)
    time.sleep(0.1)
    
    