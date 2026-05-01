import pandas as pd

class DataQualityAnalyzer:
    def __init__(self,df:pd.DataFrame):
        self.df = df

    def analyze_nulls(self) -> pd.DataFrame:
        '''
        결측값을 분석하여 반환한다
        '''
        total_rows = len(self.df)

        null_count = self.df.isna().sum()
        null_ratio = null_count / total_rows if total_rows > 0 else null_count * 0   
        result = pd.DataFrame(
            {
                "null_count" : null_count,
                "null_ratio" : null_ratio
            }
        )
        return result
    
    def analyze_duplicates(self) -> pd.DataFrame:
        '''
        전체 행 기준 중복여부를 분석하여 반환
        '''
        total_rows = len(self.df)
        dup_mask = self.df.duplicated(keep=False)
        dup_count = dup_mask.sum()
        dup_ratio = dup_count / total_rows if total_rows > 0 else 0.0

        result = pd.DataFrame(
            {
                "total_rows" : [total_rows],
                "dup_count"  : [dup_count],
                "dup_ratio"  : [dup_ratio]
            }
        )

        return result
    
    def get_duplicate_rows(self) -> pd.DataFrame:
        '''
        전체 행기준 중복된 행을 반환한다
        '''
        dup_mask = self.df.duplicated(keep=False)
        dup_rows = self.df[dup_mask].copy()

        if dup_rows.empty:
            return dup_rows
        
        return dup_rows.sort_values(
            by= list(self.df.columns)
        )




