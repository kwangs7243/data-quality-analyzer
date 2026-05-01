import pandas as pd
from src.dq_analyzer.loader import DataLoader as dl
from src.dq_analyzer.analyzer import DataQualityAnalyzer

df = dl.load_csv("data/sample_dirty_sales.csv")
dqa = DataQualityAnalyzer(df)

test = dqa.get_duplicate_rows()
print(test)
