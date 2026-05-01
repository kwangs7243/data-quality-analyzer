import pandas as pd

class DataQualityAnalyzer:
    def __init__(self,df:pd.DataFrame):
        self.df = df

    def analyze_nulls(self):
        '''
        결측값을 분석하여 반환한다
        '''
        total_rows = len(self.df)

        null_count = self.df.isna().sum()
        if total_rows == 0:
            null_ratio = 0
        else:
            null_ratio = null_count / total_rows
        result = pd.DataFrame(
            {
                "결측값 수" :null_count,
                "결측값 비중" : null_ratio
            }
        )
        return result
