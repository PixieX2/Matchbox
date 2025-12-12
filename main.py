# Matchbox - A simple way to use REST apis
# Author: Elijah Sjogren 
# Author (Bluesky): @kittycat-blue.bsky.social
# Author (Bluesky Display Name): Kitteh
# License: GNU LGPL v3.0

import requests as rq
# --  Just for processing responses -- #
import json
import xml.etree.ElementTree as xml

# -- The main class/function -- #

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

if __name__ == "__main__":
    print("This uses Matchbox - A simple way to use REST apis")
    print("Author: Elijah Sjogren")
    print("Author (Bluesky): @kittycat-blue.bsky.social")
    print("Author (Bluesky Display Name): Kitteh")
    print("License: GNU LGPL v3.0")
    print("If you didnt read the license, here it is: https://www.gnu.org/licenses/lgpl-3.0.en.html")
    print("If you are not going to play by the rules, then you are not going to play.")
    print("But.. if you are going to not publish your code, then its fine.")

