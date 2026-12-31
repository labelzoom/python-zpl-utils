#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""png-to-zpl.py: Uses the LabelZoom API to convert a PNG image to ZPL"""

import requests

image_path = 'LabelZoom_Logo_f_400px.png' # TODO: Replace this with the relative or absolute path of the image you want to convert

with open(image_path, 'rb') as f:
    image_bytes = f.read()

token = '00000000-0000-0000-0000-000000000000' # TODO: Replace with your API key
url = 'https://api.labelzoom.com/api/v2/convert/png/to/zpl'
headers = { 'Content-Type': 'image/png', 'Accept': 'text/plain', 'Authorization': f'Bearer {token}' }

try:
    response = requests.post(url, data=image_bytes, headers=headers)
    response.raise_for_status()
except requests.exceptions.RequestException as exc:
    raise SystemExit(f'Conversion failed: {exc}') from None

print(response.text)
