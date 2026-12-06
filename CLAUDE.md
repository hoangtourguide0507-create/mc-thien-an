# Ghi chú cho Claude

- Repo này Netlify deploy thẳng lên https://mc-thien-an.netlify.app mỗi khi có commit mới trên `main`. Không có bước build; thư mục gốc chính là trang web.
- Site tĩnh, HTML/CSS/JS thuần. Nội dung (chữ, đường dẫn ảnh, link Google Drive) nằm trong `content.json` (khoá phẳng). `index.html` tải file này lúc mở trang và gọi `hydrate()`. Ưu tiên sửa nội dung trong `content.json`; chỉ sửa `index.html` khi đổi bố cục, giao diện hay thêm mục mới.
- Ảnh là file WebP trong `assets/images/` (tên có hash, kèm bản nhỏ `-sm.webp` cho điện thoại; `_headers` cho cache lâu dài).
- Song ngữ: mỗi đoạn chữ có `<span class="vi">` và `<span class="en">`. Luôn sửa cả hai.
- `editor.html` vẫn nhúng ảnh mới dưới dạng base64 vào `content.json`. Khi thấy `content.json` có `data:image`, chạy `python3 tools/extract_images.py` (cần Pillow) để tách ra file WebP trước khi commit. Nếu file phình to, đừng đọc cả file vào ngữ cảnh; dùng `python3`/`jq`.
- Không xoá `_redirects`: nó giữ link `/lovestory/` của repo `love-story-mcthienan`. `_headers` tắt cache cho `content.json`.
- Mỗi lần đẩy lên `main` là một lần deploy (tốn credit Netlify), nên gộp các thay đổi nhỏ vào một commit.
