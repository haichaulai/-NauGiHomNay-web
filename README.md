# Nấu Gì Hôm Nay — Web & dữ liệu món

Repo công khai, xuất bản bằng GitHub Pages tại **https://haichaulai.github.io/-NauGiHomNay-web/**

| File | Vai trò |
|---|---|
| `index.html` | Trang giới thiệu app |
| `privacy.html` | Chính sách quyền riêng tư (dùng cho App Store Connect) |
| `support.html` | Trang hỗ trợ Việt + Anh (URL hỗ trợ trong App Store Connect; bản tiếng Anh ở `#en`) |
| `app-ads.txt` | Xác minh AdMob — **lưu ý:** AdMob chỉ đọc file ở gốc tên miền (`https://haichaulai.github.io/app-ads.txt`), nên khi có Publisher ID thật cần đặt file này vào repo `haichaulai.github.io` |
| `data/recipes.json` | **Nguồn dữ liệu món** — app tải từ `https://haichaulai.github.io/-NauGiHomNay-web/data/recipes.json` |

## Thêm / sửa món
1. Sửa `data/recipes.json`, **tăng `version`**.
2. `python3 scripts/validate_recipes.py data/recipes.json`
3. Mở PR → GitHub Action kiểm tra → merge vào `main`. App nhận bản mới trong vòng 6 giờ.

Quy định bản quyền: tự viết lại mô tả và các bước; ảnh chỉ dùng CC0 / Public Domain / CC BY (có ghi tác giả) / tự chụp, luôn có `source`.
