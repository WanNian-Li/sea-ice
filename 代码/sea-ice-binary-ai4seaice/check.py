
import xarray as xr
import os

# 数据文件夹路径，修改为你的训练/验证数据目录
data_dirs = [
    r"F:/postgraduate/11_Ice/data_nc/train"
]

files_with_sic = []
files_without_sic = []

for data_dir in data_dirs:
    for root, _, files in os.walk(data_dir):
        for f in files:
            if f.endswith(".nc"):  # 假设数据是 NetCDF 文件
                file_path = os.path.join(root, f)
                try:
                    ds = xr.open_dataset(file_path)
                    if 'nersc_sar_secondary' in ds.variables:
                        files_with_sic.append(file_path)
                    else:
                        files_without_sic.append(file_path)
                except Exception as e:
                    print(f"打开文件 {file_path} 出错: {e}")

print("===== 包含 'SIC' 的文件 =====")
for f in files_with_sic:
    print(f)
print(f"总数: {len(files_with_sic)}\n")

print("===== 不包含 'SIC' 的文件 =====")
for f in files_without_sic:
    print(f)
print(f"总数: {len(files_without_sic)}")