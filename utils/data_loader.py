import pandas as pd


def _convert_numeric_columns(df):
    for col in df.columns:
        if df[col].dtype == object:
            cleaned = df[col].astype(str).str.replace(r"[\$,]", "", regex=True)
            converted = pd.to_numeric(cleaned, errors="coerce")
            if converted.notna().sum() > 0:
                df[col] = converted
    return df


def load_data(file):
    if isinstance(file, str):
        file_name = file
    elif hasattr(file, "name"):
        file_name = file.name
    else:
        file_name = str(file)

    if file_name.endswith(".csv"):
        df = pd.read_csv(file)

    elif file_name.endswith(".xlsx"):
        df = pd.read_excel(file)

    else:
        return None

    return _convert_numeric_columns(df)