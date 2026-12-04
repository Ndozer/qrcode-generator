# QR Code Generator

A Flask web application that generates a QR code from submitted text. It can save an image to a selected path and display the generated PNG in the browser.

## Run

Install dependencies with `pip install flask qrcode[pil]`, then run `python Qrcode.py`. Open the local URL printed by Flask.

The Flask view expects a template named `templates/Qrcode.html`.
