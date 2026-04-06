import sys
import subprocess
import os

print("=== 環境檢查 ===")
print(f"Python 版本: {sys.version}")
print(f"Python 路徑: {sys.executable}")

try:
    import rasterio
    print(f"Rasterio 版本: {rasterio.__version__}")
except ImportError:
    print("❌ Rasterio 未安裝")

try:
    import pyproj
    print(f"PyProj 版本: {pyproj.__version__}")
except ImportError:
    print("❌ PyProj 未安裝")

try:
    import proj
    print(f"PROJ 路徑: {proj.proj_lib_dir()}")
except ImportError:
    print("❌ PROJ 模組無法載入")

# 檢查 conda 環境
try:
    conda_prefix = os.environ.get('CONDA_PREFIX', 'Unknown')
    print(f"Conda 環境: {conda_prefix}")
except:
    print("無法檢測 Conda 環境")

print("\n=== 建議修復指令 ===")
print("在 Anaconda Prompt 中執行以下指令：")
print("1. conda update --all")
print("2. conda clean --all")
print("3. conda install -c conda-forge proj=8.2.0 rasterio pyproj")
print("4. 或者重新創建環境：")
print("   conda create -n fresh_gis python=3.9")
print("   conda activate fresh_gis")
print("   conda install -c conda-forge proj rasterio pyproj pykrige scikit-learn matplotlib")
