# Website Thiên Ân — MC Song Ngữ

Website 1 trang (single-page), tĩnh hoàn toàn (HTML/CSS/JS thuần), không cần server hay build tool. Mở trực tiếp `index.html` là chạy.

## ✨ Sửa nội dung KHÔNG cần code — dùng editor.html

Chữ, ảnh, testimonial, video, thông tin liên hệ: tất cả sửa qua form trong `editor.html`, không cần biết HTML hay vào GitHub tạo thư mục gì cả.

**Ảnh portfolio/logo**: chọn file trực tiếp từ máy — editor sẽ **tự động nén nhẹ ảnh trong trình duyệt** trước khi lưu (không cần dùng squoosh.app/tinypng.com nữa), rồi nhúng thẳng vào `content.json`. Vì vậy vẫn nên chọn ảnh gốc không quá lớn cho mượt (dưới ~5MB/ảnh là ổn), nhưng không bắt buộc phải tự nén trước.

1. Mở file **`editor.html`** bằng trình duyệt (double-click là được)
2. Điền/sửa nội dung, chọn ảnh trực tiếp cho từng ô trong form
3. Bấm nút **"⬇ Xuất file content.json"** ở cuối trang — trình duyệt sẽ tải về 1 file `content.json`
4. Copy file `content.json` vừa tải, **đè lên** file `content.json` cũ trong thư mục `thienan-mc-site/`
5. Deploy lại như bình thường — xong!

**Muốn sửa tiếp lần sau?** Mở lại `editor.html` → bấm **"Tải file content.json đã có"** ở góc trên → chọn file `content.json` hiện tại → toàn bộ nội dung cũ (kể cả ảnh) hiện lại trong form → sửa tiếp → xuất file mới → deploy lại.

> **Ảnh đã được tách thành file riêng** (thư mục `assets/images/`, định dạng WebP, kèm bản nhỏ cho điện thoại) để trang tải nhanh. Ảnh mới chọn trong editor vẫn được nhúng tạm vào `content.json` và trang vẫn hiển thị bình thường; sau đó chạy `python3 tools/extract_images.py` (hoặc nhờ Claude) để tách chúng ra file riêng cho nhẹ.

## Cấu trúc thư mục

```
thienan-mc-site/
├── index.html               ← website chính (không cần đụng vào)
├── editor.html               ← trình chỉnh sửa nội dung — chữ, ảnh, video, liên hệ
├── content.json               ← toàn bộ nội dung hiện tại (kể cả ảnh)
├── assets/
│   └── video/                  ← video nền hero (.mp4)
└── README.md                  ← file hướng dẫn này
```

## 1. Chạy thử trên máy

**Quan trọng**: vì `index.html` và `editor.html` đều đọc file `content.json`, mở trực tiếp bằng double-click (`file://`) sẽ khiến trình duyệt **chặn việc đọc file JSON** (giới hạn bảo mật CORS) — trang vẫn hiện được nhưng sẽ dùng nội dung mặc định thay vì nội dung mới nhất trong `content.json`.

Để xem đúng bản mới nhất khi test trên máy, chạy 1 server nhẹ:

```bash
cd thienan-mc-site
python3 -m http.server 8000
```

rồi mở `http://localhost:8000`. (Cách khác: cài extension **Live Server** trong VS Code, xem hướng dẫn ở dưới.)

Sau khi deploy lên Netlify/GitHub Pages, việc đọc `content.json` sẽ luôn hoạt động bình thường vì đó là môi trường `http/https` thật, không phải `file://`.


## 2. Sửa nội dung thủ công (chỉ cần khi muốn tinh chỉnh sâu hơn editor.html)

`editor.html` đã bao phủ hầu hết nội dung thường xuyên thay đổi. Vài thứ nằm ngoài phạm vi editor, cần sửa trực tiếp trong `index.html` (mở bằng VS Code hoặc Notepad):

| Nội dung | Vị trí trong file |
|---|---|
| Favicon | thẻ `<link rel="icon">` → `assets/images/favicon.png` |
| Ảnh chia sẻ mạng xã hội | thẻ `<meta property="og:image">` → `assets/images/og-cover.jpg` (1200×630) |
| Màu sắc giao diện | 3 biến `--paper` / `--ink` / `--champagne` trong `:root` |
| Nhãn menu, chữ trên nút CTA | tìm trực tiếp trong `<nav>` |

**Video nền**: nén nhẹ trước khi dùng (dưới 8MB, .mp4, không tiếng) bằng [Handbrake](https://handbrake.fr) hoặc [CloudConvert](https://cloudconvert.com) — video nặng sẽ làm trang tải chậm trên điện thoại.

## 3. Kết nối form "Yêu cầu báo giá" để nhận trực tiếp

Form hiện dùng `mailto:` — khi bấm gửi sẽ mở app email, hoạt động nhưng hơi bất tiện. Để nhận submit thẳng vào email mà không cần server:

1. Vào [formspree.io](https://formspree.io) → đăng ký miễn phí → **New Form** → copy link dạng `https://formspree.io/f/xxxxxxxx`
2. Trong `index.html`, tìm dòng:
   ```html
   <form class="quote-form reveal" action="mailto:booking@thienan-mc.com" method="post" enctype="text/plain">
   ```
   Đổi thành:
   ```html
   <form class="quote-form reveal" action="https://formspree.io/f/xxxxxxxx" method="POST">
   ```
3. Xong — Formspree free cho phép 50 lượt gửi/tháng, đủ dùng cho nhu cầu booking cá nhân.

## 4. Đưa web lên mạng (miễn phí)

### Cách nhanh nhất — Netlify Drop (không cần tài khoản)
1. Vào **[app.netlify.com/drop](https://app.netlify.com/drop)**
2. Kéo thả **cả thư mục `thienan-mc-site`** vào (không phải chỉ file index.html — cần giữ nguyên `content.json`, `editor.html`, và thư mục `assets/`)
3. Có link ngay, dạng `ten-ngau-nhien.netlify.app`

### Cách chuyên nghiệp hơn — GitHub Pages (dễ cập nhật về sau)
1. Tạo tài khoản [GitHub](https://github.com) nếu chưa có
2. Tạo repository mới (Public), tên gợi ý: `thienan-mc-site`
3. Upload toàn bộ nội dung thư mục `thienan-mc-site/` (giữ nguyên cấu trúc `assets/`)
4. Vào **Settings → Pages** → Source chọn nhánh `main`, thư mục `/root` → **Save**
5. Sau 1–2 phút, web chạy tại `https://ten-tai-khoan.github.io/thienan-mc-site`

## 5. Gắn domain riêng (tuỳ chọn)

Nếu muốn dùng tên miền riêng (vd. `thienan-mc.vn`):
1. Mua domain tại Mắt Bão, Nhân Hòa, PA Vietnam, hoặc Namecheap
2. Vào phần quản lý DNS của domain
3. Trên Netlify: **Site settings → Domain management → Add custom domain**, làm theo hướng dẫn trỏ DNS (thường là thêm bản ghi CNAME hoặc A record)
4. Trên GitHub Pages: **Settings → Pages → Custom domain**, tương tự

## 6. Checklist trước khi công khai

- [ ] Đã thay ảnh/video thật, không còn ô "IMG 01", "LOGO" placeholder
- [ ] Đã kiểm tra số điện thoại, email, Zalo, Instagram đúng
- [ ] Mở thử trên điện thoại thật (không chỉ xem trên máy tính)
- [ ] Bấm thử nút "Gọi ngay", link Zalo, gửi thử form báo giá
- [ ] Nếu dùng video nền: kiểm tra tốc độ tải trên mạng 4G
- [ ] Đổi `assets/images/favicon.png` và `og-cover.jpg` để khi share link lên Zalo/Facebook có ảnh đại diện đẹp

## Ghi chú kỹ thuật

- Trang tự thêm tham số chống cache khi tải `content.json` (`content.json?v=...`), và file `_headers` (chỉ áp dụng khi deploy trên Netlify) yêu cầu Netlify không lưu cache file này ở CDN — giúp nội dung cập nhật gần như ngay lập tức sau khi deploy thay vì phải đợi vài phút để cache hết hạn. Nếu deploy trên GitHub Pages, GitHub không đọc file `_headers` (đây là tính năng riêng của Netlify) — tham số chống cache trong code vẫn có tác dụng, nhưng có thể vẫn cần đợi 1-2 phút để GitHub Pages cập nhật CDN của họ.
- Không cần Node.js, npm, hay bất kỳ công cụ build nào — thuần HTML/CSS/JS
- Nội dung tách riêng vào `content.json`, đọc bằng JavaScript lúc trang tải — sửa nội dung qua `editor.html` mà không cần chạm vào code của `index.html`
- Nếu `content.json` bị thiếu hoặc không đọc được (vd. mở bằng `file://`), trang tự dùng nội dung mặc định có sẵn trong `index.html` — không bao giờ hiện trang trắng
- Font chữ tải từ Google Fonts (Playfair Display, Montserrat, Inter) — cần internet để hiển thị đúng font, có fallback nếu mất mạng
- Hỗ trợ song ngữ Việt/Anh (nút chuyển ở góc trên) và tự động lưu lựa chọn ngôn ngữ vào trình duyệt người dùng
- Tự động tắt hiệu ứng chuyển động nếu người dùng bật "Reduced Motion" trong hệ điều hành (hỗ trợ accessibility)
