import pandas as pd
from pathlib import Path

from pandas.errors import EmptyDataError, ParserError


def _convert_numeric_columns(df):
    for col in df.columns:
        if df[col].dtype == object:
            cleaned = df[col].astype(str).str.replace(r"[\$,]", "", regex=True)
            converted = pd.to_numeric(cleaned, errors="coerce")
            if converted.notna().sum() > 0:
                df[col] = converted
    return df


def load_data(file):
    if isinstance(file, (str, Path)):
        file_name = str(file)
    elif hasattr(file, "name"):
        file_name = file.name
    else:
        file_name = str(file)

    try:
        if file_name.endswith(".csv"):
            df = pd.read_csv(file)
        elif file_name.endswith(".xlsx"):
            df = pd.read_excel(file)
        else:
            raise ValueError("Unsupported file type. Please upload a CSV or XLSX file.")
    except (EmptyDataError, ParserError) as exc:
        raise ValueError(f"No valid data found in file: {file_name}") from exc
    except Exception as exc:
        raise ValueError(f"Failed to load file '{file_name}': {exc}") from exc

    return _convert_numeric_columns(df)
