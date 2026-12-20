import unittest
from unittest.mock import patch
import catalog

class Directory(unittest.TestCase):
    def test_merge(self):
        rows = [dict(name='x',registry=reg,category=cat) for reg,cat in [('pub','a'),('pub','b'),('npm','c')]]
        result = catalog.unique(rows)
        self.assertEqual(len(result),2)
        self.assertEqual(result[0]['categories'],['a','b'])

    @patch('catalog.urllib.request.urlopen')
    def test_lookup(self, request):
        request.return_value.__enter__.return_value.read.return_value = b'{"info":{"version":"1.0"}}'
        self.assertEqual(catalog.version(dict(name='example',registry='pypi')),'1.0')
