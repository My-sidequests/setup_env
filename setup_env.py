#!/usr/bin/env python3
import sys
import webbrowser

envs = {
    "pentest": {
        "hackthebox": "https://academy.hackthebox.com/app/dashboard",
        "rootme": "https://www.root-me.org/fr/Challenges/"
    },
    "braingym": {
        "leetcode": "https://leetcode.com/explore/",
        "brilliant": "https://brilliant.org/",
        "lichess": "https://lichess.org/"
    },
    "dev": {
        "bootdev": "https://www.boot.dev/dashboard",
        "github": "https://github.com/"
    }
}

if len(sys.argv) < 2:
    print("Usage: python setup_env.py <env>")
    print("\nCurrently available environments:\n")
    print(" pentest  - cybersecurity practice")
    print(" braingym - logic exercises")
    print(" dev      - coding courses")
    sys.exit(1)

env = sys.argv[1]

if env in envs:
    for site, url in envs[env].items():
        print(f"Opening {site}...")
        webbrowser.open(url)
else:
    print("Error: environment not found")
