# -*- coding: utf-8 -*-
"""Web framework + network requests: flask, requests"""
import flask
import requests

# Verify the Flask import
print("flask version:", flask.__version__)

# requests example
resp = requests.get("https://httpbin.org/get")
print("requests status:", resp.status_code)