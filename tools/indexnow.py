#!/usr/bin/env python3
"""Tells search engines that take IndexNow (Bing, Yandex, Naver, Seznam…) about
every page of the deployed docs site: the URLs of its sitemap.xml. Run it after
deploying site/ to GitHub Pages, once the key file is live.

    python3 tools/indexnow.py
"""

import json
import re
import urllib.request

from preview import INDEXNOW_KEY, SITE


def main():
    sitemap = urllib.request.urlopen(SITE + "sitemap.xml").read().decode()
    urls = re.findall(r"<loc>([^<]+)</loc>", sitemap)
    host = re.match(r"https://([^/]+)", SITE).group(1)
    body = json.dumps({"host": host, "key": INDEXNOW_KEY, "keyLocation": f"{SITE}{INDEXNOW_KEY}.txt",
                       "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req) as res:
        print(f"IndexNow: {res.status} for {len(urls)} URLs")


if __name__ == "__main__":
    main()
