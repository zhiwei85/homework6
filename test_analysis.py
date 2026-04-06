import pandas as pd
import numpy as np
from pyproj import Transformer

print("=== 測試分析環境 ===")

# 測試資料載入
print("1. 測試資料載入...")
try:
    df = pd.read_csv('data/rain_20240929.csv')
    print(f"   山陀兒颱風資料形狀: {df.shape}")
    print(f"   欄位: {list(df.columns)}")
except Exception as e:
    print(f"   錯誤: {e}")

# 測試篩選
print("\n2. 測試縣市篩選...")
target_counties = ['花蓮縣', '宜蘭縣']
try:
    filtered = df[df['CountyName'].isin(target_counties)]
    print(f"   花蓮+宜蘭測站數: {len(filtered)}")
    print(f"   縣市分布: {filtered['CountyName'].value_counts().to_dict()}")
except Exception as e:
    print(f"   錯誤: {e}")

# 測試雨量過濾
print("\n3. 測試雨量過濾...")
try:
    rainfall_col = 'Past1hr'
    valid_rain = filtered[
        (filtered[rainfall_col] != -998) & 
        (filtered[rainfall_col] != 0) &
        (filtered[rainfall_col] > 0)
    ]
    print(f"   有效降雨測站數: {len(valid_rain)}")
    print(f"   雨量範圍: {valid_rain[rainfall_col].min():.1f} - {valid_rain[rainfall_col].max():.1f} mm")
except Exception as e:
    print(f"   錯誤: {e}")

# 測試座標轉換
print("\n4. 測試座標轉換...")
try:
    transformer = Transformer.from_crs("EPSG:4326", "EPSG:3826", always_xy=True)
    x, y = transformer.transform(121.0, 24.0)
    print(f"   座標轉換測試: (121.0, 24.0) -> ({x:.2f}, {y:.2f})")
    print("   EPSG:3826 轉換成功")
except Exception as e:
    print(f"   錯誤: {e}")

print("\n=== 基本測試完成 ===")
print("請在 Jupyter Notebook 中執行 Week6_Shootout.ipynb 進行完整分析")
