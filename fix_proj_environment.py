#!/usr/bin/env python
"""
修復 PROJ 環境問題的腳本
"""
import subprocess
import sys
import os

def run_command(cmd, description):
    """執行指令並顯示結果"""
    print(f"\n🔧 執行: {description}")
    print(f"指令: {cmd}")
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, check=True)
        print(f"✓ 成功: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 失敗: {e.stderr}")
        return False

def main():
    print("=== PROJ 環境修復工具 ===")
    
    # 檢查是否在 conda 環境中
    if 'CONDA_DEFAULT_ENV' not in os.environ:
        print("❌ 請在 Conda 環境中執行此腳本")
        return
    
    current_env = os.environ.get('CONDA_DEFAULT_ENV', 'base')
    print(f"當前環境: {current_env}")
    
    # 修復步驟
    commands = [
        ("conda update --all", "更新所有套件"),
        ("conda clean --all -y", "清理快取"),
        ("conda install -c conda-forge proj=8.2.0 --force-reinstall -y", "重新安裝 PROJ"),
        ("conda install -c conda-forge rasterio pyproj --force-reinstall -y", "重新安裝 GIS 套件"),
    ]
    
    for cmd, desc in commands:
        if not run_command(cmd, desc):
            print(f"⚠️  {desc} 失敗，但繼續執行...")
    
    print("\n=== 驗證修復 ===")
    
    # 驗證安裝
    try:
        import rasterio
        from rasterio.crs import CRS
        test_crs = CRS.from_epsg(3826)
        print(f"✓ EPSG:3826 測試成功: {test_crs}")
    except Exception as e:
        print(f"❌ EPSG:3826 測試失敗: {e}")
        return False
    
    print("\n🎉 修復完成！請重新啟動 Jupyter 並執行分析。")
    return True

if __name__ == "__main__":
    main()
