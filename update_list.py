# -*- coding: utf-8 -*-
"""重新扫描 animations 文件夹并生成 list.json（供 GitHub Pages / HTTP 模式使用）。"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
ANIM = os.path.join(BASE, "animations")
rels = []
if os.path.isdir(ANIM):
    for dp, dn, fn in os.walk(ANIM):
        dn[:] = sorted(d for d in dn if not d.startswith("."))
        for f in fn:
            if f.lower().endswith(".swf"):
                rels.append(os.path.relpath(os.path.join(dp, f), ANIM).replace(os.sep, "/"))
rels.sort(key=lambda s: (os.path.dirname(s).lower(), s.lower()))
with open(os.path.join(BASE, "list.json"), "w", encoding="utf-8") as f:
    json.dump(rels, f, ensure_ascii=False, indent=1)
print("扫描目录: %s" % ANIM)
print("找到 %d 个 SWF 文件:" % len(rels))
for r in rels:
    print("  " + r)
print("list.json 已更新。")
