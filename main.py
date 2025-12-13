# Matchbox - A simple way to use REST apis
# Author: Elijah Sjogren 
# Author (Bluesky): @kittycat-blue.bsky.social
# Author (Bluesky Display Name): Kitteh
# License: GNU LGPL v3.0

import requests as rq
import time,os # For rickroll
# --  Just for processing responses -- #
import json
import xml.etree.ElementTree as xml

# -- The main class/functions -- #

class API:
    def __init__(self, url):
        self.url = url
    def post(self, data):
        return rq.post(self.url, data)
    def get(self):
        return rq.get(self.url)
    def put(self, data):
        return rq.put(self.url, data)
    def delete(self): # I really dont know why this exists... when is it used?
        return rq.delete(self.url)
    def smart_get(self):
        if self.url.endswith(".json"):
            return json.loads(rq.get(self.url).text)
        elif self.url.endswith(".xml"):
            return xml.fromstring(rq.get(self.url).text)
    def smart_post(self, data):
        if self.url.endswith(".json"):
            return json.loads(rq.post(self.url, data).text)
        elif self.url.endswith(".xml"):
            return xml.fromstring(rq.post(self.url, data).text)
    def smart_put(self, data):
        if self.url.endswith(".json"):
            return json.loads(rq.put(self.url, data).text)
        elif self.url.endswith(".xml"):
            return xml.fromstring(rq.put(self.url, data).text)
    def smart_delete(self):
        if self.url.endswith(".json"):
            return json.loads(rq.delete(self.url).text)
        elif self.url.endswith(".xml"):
            return xml.fromstring(rq.delete(self.url).text)

if not __name__ == "__main__": # If its being imported into another file
    print("This uses Matchbox - A simple way to use REST apis")
    print("Author: Elijah Sjogren")
    print("Author (Bluesky): @kittycat-blue.bsky.social")
    print("Author (Bluesky Display Name): Kitteh")
    print("License: GNU LGPL v3.0")
    print("If you didnt read the license, here it is: https://www.gnu.org/licenses/lgpl-3.0.en.html")
    print("If you are not going to play by the rules, then you are not going to play.")
    print("But.. if you are going to not publish your code, then its fine.")
else:
    try:
        print("Hey ur doing it wrong. You need to import this file instead of running it.")
        print("Well ur already here... so...")
        time.sleep(5) 
        print("Never gonna give you up")
        time.sleep(1)
        print("Never gonna let you down")
        time.sleep(1)
        print("Never gonna run around and desert you")
        time.sleep(1)
        print("Never gonna make you cry")
        time.sleep(1)
        print("Never gonna say goodbye")
        os.system("start https://www.youtube.com/watch?v=oGFSnHnjqso") # Never gonna give you up 4k 60fps
    except:
        os.system("start https://www.youtube.com/watch?v=oGFSnHnjqso") # Never gonna give you up 4k 

