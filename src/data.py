from pathlib import Path
import polars as pl

DEFAULT_DATA_PATH = Path("data") / "AI_Human.csv"

def load_ai_human(path: str | Path = DEFAULT_DATA_PATH):
    print(f"Загрузка данных из {path}")

    df = pl.read_csv(path)

    df = df.rename({col: col.strip() for col in df.columns})

    df = df.filter(
        pl.col("text").is_not_null() & 
        (pl.col("text").str.strip_chars() != "")
    )
    
    print(f"Успешно загружено строк: {len(df)}")
    return df