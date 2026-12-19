#!/usr/bin/env bash

# You can edit the test.

python3 app.py -q "cats" -m 3
sleep 5

python3 app.py -q "python programming" --region "en-us"
sleep 5

python3 app.py -q "linux" -a "linux.org"
sleep 5

python3 app.py -q "iphone" -se "duckduckgo"
sleep 5

python3 app.py -q "software" -m 2 -a "github.com" -r "en-us" -se "brave"
