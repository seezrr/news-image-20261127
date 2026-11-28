import os
import shutil

src = os.path.join(os.path.dirname(__file__), "entry.png")
dst = "/output/entry.png"
os.makedirs(os.path.dirname(dst), exist_ok=True)
shutil.copyfile(src, dst)
