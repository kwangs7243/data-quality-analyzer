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
        if total_rows == 0:
            null_ratio = 0
        else:
            null_ratio = null_count / total_rows
        result = pd.DataFrame(
            {
                "결측값 수" : null_count,
                "결측값 비중" : null_ratio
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
        if total_rows == 0:
            dup_ratio = 0
        else:
            dup_ratio =  dup_count / total_rows

        result = pd.DataFrame(
            {
                "중복 행 수" : [dup_count],
                "중복행 비중" : [dup_ratio]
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




