def get_summary(df, column):
    return {
        "Total": round(df[column].sum(), 2),
        "Average": round(df[column].mean(), 2),
        "Maximum": round(df[column].max(), 2),
        "Minimum": round(df[column].min(), 2)
    }
