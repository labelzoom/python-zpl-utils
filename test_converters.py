"""Exercise both example scripts without credentials or network access."""

import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import mock_open, patch

import requests


SCRIPTS = ('pdf-to-zpl.py', 'png-to-zpl.py')


def convert(script, status, body):
    response = requests.Response()
    response.status_code = status
    response.raw = io.BytesIO(body)
    with patch('requests.post', return_value=response):
        with patch('builtins.open', mock_open(read_data=b'input')):
            runpy.run_path(str(Path(__file__).with_name(script)))


class ConversionTests(unittest.TestCase):
    def test_success_prints_zpl(self):
        for script in SCRIPTS:
            with self.subTest(script=script), redirect_stdout(io.StringIO()) as output:
                convert(script, 200, b'^XA^XZ')
                self.assertEqual(output.getvalue(), '^XA^XZ\n')

    def test_http_error_is_not_label_output(self):
        for script in SCRIPTS:
            for status in (401, 503):
                with self.subTest(script=script, status=status):
                    with redirect_stdout(io.StringIO()) as output:
                        with self.assertRaises(SystemExit) as error:
                            convert(script, status, b'error page')
                    self.assertIn(str(status), str(error.exception))
                    self.assertEqual(output.getvalue(), '')
