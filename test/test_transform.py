import unittest
import pandas as pd
from utils.transform import transform_to_DataFrame, transform_data

class TestTransform(unittest.TestCase):

    def test_transform_to_dataframe(self):
        sample_data = [{"name": "Produk A", "price": "1000"}]
        df = transform_to_DataFrame(sample_data)
        self.assertIsInstance(df, pd.DataFrame)
        self.assertEqual(df.iloc[0]["name"], "Produk A")

    def test_transform_data(self):
        df = pd.DataFrame([
            {"name": "Produk A", "price": "1000"},
            {"name": "Produk B", "price": "2000"}
        ])
        transformed_df = transform_data(df)
        self.assertFalse(transformed_df.empty)
        self.assertEqual(len(transformed_df), 2)

if __name__ == "__main__":
    unittest.main()
