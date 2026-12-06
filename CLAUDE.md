# Ghi chú cho Claude

- Repo này Netlify deploy thẳng lên https://mc-thien-an.netlify.app mỗi khi có commit mới trên `main`. Không có bước build; thư mục gốc chính là trang web.
- Site tĩnh, HTML/CSS/JS thuần. Nội dung (chữ, ảnh base64, link Google Drive) nằm trong `content.json` (khoá phẳng). `index.html` tải file này lúc mở trang và gọi `hydrate()`. Ưu tiên sửa nội dung trong `content.json`; chỉ sửa `index.html` khi đổi bố cục, giao diện hay thêm mục mới.
- Song ngữ: mỗi đoạn chữ có `<span class="vi">` và `<span class="en">`. Luôn sửa cả hai.
- Đừng đọc cả `content.json` vào ngữ cảnh (khoảng 1,5 MB). Dùng `python3`/`jq` để đọc hoặc sửa từng khoá.
- Không xoá `_redirects`: nó giữ link `/lovestory/` của repo `love-story-mcthienan`. `_headers` tắt cache cho `content.json`.
- Mỗi lần đẩy lên `main` là một lần deploy (tốn credit Netlify), nên gộp các thay đổi nhỏ vào một commit.
