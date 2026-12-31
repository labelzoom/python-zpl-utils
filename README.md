![LabelZoom Logo](LabelZoom_Logo_f_400px.png)
# python-zpl-utils
A collection of Python scripts to improve the experience of owning a Zebra printer

`pdf-to-zpl.py` and `png-to-zpl.py` write ZPL to standard output. On a request
failure or HTTP 4xx/5xx response, they report the error on standard error and
exit with a nonzero status. Check the exit status before printing a label.

With `requests` installed, run `python -m unittest discover -v` to test both
converters without an API key or printer.
