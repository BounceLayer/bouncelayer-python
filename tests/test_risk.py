import io
import json
import unittest
from unittest import mock

from bouncelayer import BounceLayer, BounceLayerError


class RiskTest(unittest.TestCase):
    def test_sends_post_with_email_in_body(self):
        with mock.patch("urllib.request.urlopen", return_value=io.BytesIO(b'{"success": true}')) as urlopen:
            res = BounceLayer(api_key="test").intelligence.analyze_risk(" A+b@Example.com ")
        req = urlopen.call_args[0][0]
        self.assertEqual(req.get_method(), "POST")
        self.assertEqual(req.full_url, "https://api.bouncelayer.com/v1/intelligence/risk")
        self.assertEqual(json.loads(req.data), {"email": "a+b@example.com"})
        self.assertTrue(res["success"])

    def test_refuses_bare_domain(self):
        with mock.patch("urllib.request.urlopen") as urlopen:
            with self.assertRaises(BounceLayerError):
                BounceLayer(api_key="test").intelligence.analyze_risk("example.com")
        urlopen.assert_not_called()


if __name__ == "__main__":
    unittest.main()
