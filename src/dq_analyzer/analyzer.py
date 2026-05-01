import pandas as pd

class DataQualityAnalyzer:
    def __init__(self,df:pd.DataFrame):
        self.df = df

    def analyze_nulls(self) -> pd.DataFrame:
        '''
        결측값을 분석하여 반환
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
        전체 행기준 중복된 행을 반환
        '''
        dup_mask = self.df.duplicated(keep=False)
        dup_rows = self.df[dup_mask].copy()

        if dup_rows.empty:
            return dup_rows
        
        return dup_rows.sort_values(
            by= list(self.df.columns),
            kind="stable"
        )
    def analyze_types(self) -> pd.DataFrame:
        '''
        컬럼별 dtype과 추정타입을 분석하여 반환
        '''
        result = []
        for column in self.df.columns:
            series = self.df[column]
            non_null = series.dropna()
            total = len(non_null)

            original_dtype = str(series.dtype)

            numeric_converted = pd.to_numeric(non_null, errors="coerce")
            numeric_ratio = (
                numeric_converted
                .notna()
                .sum() 
                / total 
                if total > 0 else 0.0
                ).round(2)

            inferred_type = "string"
            if numeric_ratio >= 0.8:
                inferred_type = "numeric"
                datetime_ratio = 0.0
            else:
                datetime_converted = pd.to_datetime(non_null, errors="coerce")
                datetime_ratio = (
                    datetime_converted
                    .notna()
                    .sum() 
                    / total 
                    if total > 0 else 0.0
                    ).round(2)
                if datetime_ratio >= 0.8:
                    inferred_type = "datetime"
            result.append(
                {
                    "column" : column,
                    "original_dtype" : original_dtype,
                    "inferred_type" : inferred_type,
                    "numeric_ratio" : numeric_ratio,
                    "datetime_ratio" : datetime_ratio
                }
            )

        return pd.DataFrame(result)






