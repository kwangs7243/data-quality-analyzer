from .errors import DataLoadError
import pandas as pd
class DataLoader:
    @staticmethod
    def load_csv(file_path:str) -> pd.DataFrame:
        try: 
            df = pd.read_csv(
                file_path, 
                encoding="utf-8-sig",
                na_values=["", " ", "NA", "N/A", "null", "None", "-" ]
                )
        except FileNotFoundError as e:
            raise DataLoadError(f"파일을 찾을 수 없습니다 : {file_path}") from e
        return df