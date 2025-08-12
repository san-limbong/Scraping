import pandas as pd

EXCHANGE_RATE = 16000  

dirty_patterns = {
    "Title": ["Unknown Product"],
    "Rating": ["Invalid Rating / 5", "Not Rated"],
    "Price": ["Price Unavailable", None, "No Price"]
}

def transform_to_DataFrame(data):
    try:
        df = pd.DataFrame(data)
        return df
    except Exception as e:
        print(f"[ERROR] transform_to_DataFrame gagal: {e}")
        return pd.DataFrame()

def transform_data(df):
    try:
        if df is None:
            print("[WARNING] transform_data menerima None sebagai input.")
            return pd.DataFrame()
        if not isinstance(df, pd.DataFrame):
            print("[WARNING] transform_data menerima tipe bukan DataFrame.")
            return pd.DataFrame()

        for col in ["Title", "Price", "Rating", "Colors", "Size", "Gender", "Timestamp"]:
            if col not in df.columns:
                df[col] = pd.NA

        for col, invalid_values in dirty_patterns.items():
            try:
                df = df[~df[col].isin(invalid_values)]
            except Exception:
                df = df[~df[col].astype(str).isin([str(x) for x in invalid_values])]

        try:
            df["Price"] = df["Price"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False)
            df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
            df["Price"] = (df["Price"].fillna(0.0) * EXCHANGE_RATE).astype(float)
        except Exception as e_price:
            print(f"[WARNING] Gagal konversi Price: {e_price}")
            df["Price"] = 0.0

        try:
            df["Rating"] = df["Rating"].astype(str).str.extract(r"([\d\.]+)")[0]
            df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce").fillna(0.0)
        except Exception as e_rating:
            print(f"[WARNING] Gagal konversi Rating: {e_rating}")
            df["Rating"] = 0.0

        try:
            df["Colors"] = df["Colors"].astype(str).str.extract(r"(\d+)")[0]
            df["Colors"] = pd.to_numeric(df["Colors"], errors="coerce").fillna(0).astype("int64")
        except Exception as e_colors:
            print(f"[WARNING] Gagal konversi Colors: {e_colors}")
            df["Colors"] = 0

        try:
            df["Size"] = df["Size"].astype(str).str.replace("Size: ", "", regex=False).replace("nan", pd.NA)
            df["Size"] = df["Size"].astype("string")
        except Exception as e_size:
            print(f"[WARNING] Gagal membersihkan Size: {e_size}")
            df["Size"] = df["Size"].astype("string", errors="ignore")

        try:
            df["Gender"] = df["Gender"].astype(str).str.replace("Gender: ", "", regex=False).replace("nan", pd.NA)
            df["Gender"] = df["Gender"].astype("string")
        except Exception as e_gender:
            print(f"[WARNING] Gagal membersihkan Gender: {e_gender}")
            df["Gender"] = df["Gender"].astype("string", errors="ignore")

        try:
            df["Timestamp"] = df["Timestamp"].astype("string")
        except Exception:
            df["Timestamp"] = df.get("Timestamp", pd.Series([""] * len(df))).astype("string")

        return df.reset_index(drop=True)

    except Exception as e:
        print(f"[ERROR] transform_data gagal: {e}")
        return pd.DataFrame()
