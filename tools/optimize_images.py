"""可选工具：把作品图片压缩到适合网页的大小（最长边 2000px，JPEG 质量 82）。
用法：python3 tools/optimize_images.py projects/作品文件夹名
需要先安装：pip install pillow
"""
import sys, pathlib
from PIL import Image, ImageOps
MAX = 2000
for folder in sys.argv[1:] or ["projects"]:
    for f in pathlib.Path(folder).rglob("*"):
        if f.suffix.lower() not in (".jpg", ".jpeg", ".png"):
            continue
        im = ImageOps.exif_transpose(Image.open(f))
        before = f.stat().st_size
        im.thumbnail((MAX, MAX))
        if f.suffix.lower() == ".png" and im.mode in ("RGBA", "LA", "P"):
            im.save(f, optimize=True)
        else:
            im.convert("RGB").save(f, quality=82, optimize=True, progressive=True)
        print(f"{f}: {before//1024}KB -> {f.stat().st_size//1024}KB")
