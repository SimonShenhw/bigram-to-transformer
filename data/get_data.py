# Download Tiny Shakespeare (~1.1 MB) if data/input.txt is missing.
# 如果 data/input.txt 不存在，运行本脚本重新下载。
# The dataset is public domain and small, so input.txt is also committed directly.
# 数据集是公有领域且很小，因此 input.txt 也直接随仓库提交。
import urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
out = Path(__file__).parent / "input.txt"

if out.exists():
    print(f"{out} already exists ({out.stat().st_size:,} bytes) — nothing to do.")
else:
    urllib.request.urlretrieve(URL, out)
    print(f"downloaded {out} ({out.stat().st_size:,} bytes)")
