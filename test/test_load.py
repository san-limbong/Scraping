import unittest
import pandas as pd
import tempfile
import os
from unittest.mock import patch, MagicMock
from utils.load import save_to_csv, store_to_postgre, store_to_google_sheets

class TestLoad(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({"name": ["Produk A"], "price": [1000]})
        self.csv_path = os.path.join(tempfile.gettempdir(), "test_output.csv")  

    def tearDown(self):
        if os.path.exists(self.csv_path):
            os.remove(self.csv_path)

    def test_save_to_csv(self):
        save_to_csv(self.df, self.csv_path)
        self.assertTrue(os.path.exists(self.csv_path))

    @patch("utils.load.create_engine")
    def test_store_to_postgre(self, mock_engine):
        mock_conn = MagicMock()
        mock_engine.return_value.connect.return_value.__enter__.return_value = mock_conn
        store_to_postgre(self.df, "postgresql://user:pass@localhost:5432/dbname")
        mock_conn.execute.assert_not_called()

    @patch("utils.load.build")
    @patch("utils.load.Credentials.from_service_account_file")
    def test_store_to_google_sheets(self, mock_creds, mock_build):
        mock_service = MagicMock()
        mock_build.return_value.spreadsheets.return_value = mock_service
        store_to_google_sheets(self.df, "sheet_id", "Sheet1!A1", "fake.json")
        mock_service.values().update.assert_called()

if __name__ == "__main__":
    unittest.main()
