#!/usr/bin/env python3
"""Tách ảnh base64 trong content.json ra thành file WebP riêng.

Chạy từ thư mục gốc của repo:  python3 tools/extract_images.py
Cần Pillow (pip install pillow).

- Mỗi ảnh nhúng dạng data:image/... được lưu thành
  assets/images/<nhóm>/<tên>.<hash>.webp (bản đầy đủ, tối đa 1600px)
  và <tên>.<hash>-sm.webp (bản nhỏ 640px cho điện thoại).
- Giá trị trong content.json được thay bằng đường dẫn tới file đó.
- Tên file có hash nội dung, nên Netlify được phép cache lâu dài:
  đổi ảnh thì tên file đổi theo.
- Ảnh đã là đường dẫn thì bỏ qua, nên chạy lại nhiều lần vẫn an toàn.
"""
import base64, hashlib, io, json, os, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content.json')
FULL_W, SMALL_W, QUALITY = 1600, 640, 80


def target(key):
    if key.startswith('gallery_'):
        rest = key[len('gallery_'):]
        group, _, n = rest.rpartition('_')
        return 'gallery', f'{group}-{n}'
    if key.startswith('logo_'):
        return 'logos', key.replace('_', '-')
    return 'misc', key.replace('_', '-')


def save(im, path, width):
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(path, 'WEBP', quality=QUALITY, method=6)


def main():
    with open(CONTENT, encoding='utf-8') as f:
        data = json.load(f)
    changed = 0
    for key, val in data.items():
        if not (isinstance(val, str) and val.startswith('data:image')):
            continue
        raw = base64.b64decode(val.split(',', 1)[1])
        im = Image.open(io.BytesIO(raw))
        im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
        folder, name = target(key)
        h = hashlib.sha1(raw).hexdigest()[:8]
        rel = f'assets/images/{folder}/{name}.{h}.webp'
        os.makedirs(os.path.join(ROOT, 'assets/images', folder), exist_ok=True)
        save(im, os.path.join(ROOT, rel), FULL_W)
        save(im, os.path.join(ROOT, rel[:-5] + '-sm.webp'), SMALL_W)
        data[key] = rel
        changed += 1
        print(f'{key} -> {rel}')
    if changed:
        with open(CONTENT, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(f'Đã tách {changed} ảnh.' if changed else 'Không còn ảnh nhúng nào.')


if __name__ == '__main__':
    sys.exit(main())
