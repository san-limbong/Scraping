import unittest
from unittest.mock import patch, Mock
from utils.extract import fetching_content, scrape_products

class TestExtract(unittest.TestCase):

    @patch("utils.extract.requests.Session")
    def test_fetching_content_success(self, mock_session):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.content = b"<html><body>Test</body></html>"
        mock_session.return_value.get.return_value = mock_response

        result = fetching_content("https://example.com")
        self.assertEqual(result, b"<html><body>Test</body></html>")

    @patch("utils.extract.requests.Session")
    def test_fetching_content_failure(self, mock_session):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.content = None 
        mock_session.return_value.get.return_value = mock_response

        result = fetching_content("https://example.com")
        self.assertIsNone(result)

    @patch("utils.extract.fetching_content")
    def test_scrape_products_empty(self, mock_fetch):
        mock_fetch.return_value = None
        products = scrape_products("https://fakeurl.com", max_pages=1)
        self.assertEqual(products, [])

if __name__ == "__main__":
    unittest.main()


