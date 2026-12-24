# Bằng chứng FR-08 — Giá trị ô dashboard = Kết quả SQL trực tiếp

- **Người thực hiện:** Lê Thanh Hiếu (DH52300548)
- **Dashboard:** `BaiLam/dashboard/index.html`
- **Script kiểm chứng:** `BaiLam/dashboard/validate_dashboard_vs_sql.py`
- **Dữ liệu gốc:** `BaiLam/harness/fct_chi_so.csv`
- **Thời điểm:** 16/11/2026

---

## Kết quả: **24/24 ô dashboard khớp SQL trực tiếp** ✅

| Mã chỉ số | Năm/Khóa | Chiều | SQL trực tiếp | Dashboard | Khớp |
|---|---|---|---:|---:|:---:|
| M01-tong | 2022-2023 | toàn trường | 123.00 | 123.00 | ✅ |
| M01-tong | 2023-2024 | toàn trường | 254.00 | 254.00 | ✅ |
| M01-tong | 2024-2025 | toàn trường | 245.00 | 245.00 | ✅ |
| M01-tong | 2025-2026 | toàn trường | 237.00 | 237.00 | ✅ |
| M02 | 2022-2023 | toàn trường | 47.15 | 47.15 | ✅ |
| M02 | 2023-2024 | toàn trường | 50.79 | 50.79 | ✅ |
| M02 | 2024-2025 | toàn trường | 50.20 | 50.20 | ✅ |
| M02 | 2025-2026 | toàn trường | 51.05 | 51.05 | ✅ |
| M03 | 2022-2023 | toàn trường | 2.00 | 2.00 | ✅ |
| M03 | 2023-2024 | toàn trường | 9.00 | 9.00 | ✅ |
| M03 | 2024-2025 | toàn trường | 8.00 | 8.00 | ✅ |
| M03 | 2025-2026 | toàn trường | 7.00 | 7.00 | ✅ |
| M04 | khóa 2022 | toàn trường | 10.57 | 10.57 | ✅ |
| M05 | khóa 2022 | toàn trường | 76.42 | 76.42 | ✅ |
| M06-tong | 2024-2025 | toàn trường | 60.00 | 60.00 | ✅ |
| M06-tong | 2025-2026 | toàn trường | 60.00 | 60.00 | ✅ |
| M07 | 2024-2025 | toàn trường | 31.67 | 31.67 | ✅ |
| M07 | 2025-2026 | toàn trường | 31.67 | 31.67 | ✅ |
| M08-tong | 2024-2025 | toàn trường | 3.95 | 3.95 | ✅ |
| M08-tong | 2025-2026 | toàn trường | 2.27 | 2.27 | ✅ |
| M09 | 2022-2023 | toàn trường | 4.00 | 4.00 | ✅ |
| M09 | 2023-2024 | toàn trường | 4.00 | 4.00 | ✅ |
| M09 | 2024-2025 | toàn trường | 4.00 | 4.00 | ✅ |
| M09 | 2025-2026 | toàn trường | 4.00 | 4.00 | ✅ |

---

## FR-08: Xác nhận tính chỉ đọc

Dashboard `index.html`:
- ✅ Không có `<input>`, `<textarea>`, `<select>` nào cho phép sửa số
- ✅ Không có form submit hay API POST
- ✅ Toàn bộ dữ liệu nhúng sẵn từ pipeline output (`fct_chi_so.csv`) — không nhập tay
- ✅ Tài khoản: file HTML tĩnh, không có backend → không thể ghi DB (FR-08, NFR-01)

## NFR-04: Xác nhận tra công thức từ dashboard

Mỗi chỉ số trên dashboard có nút **"🔍 Xem công thức (NFR-04)"** hiển thị:
- Công thức tính (cong_thuc)
- Cột/bảng nguồn (cot_nguon)
- Đơn vị tính
- Dòng tham chiếu trong `metric_definitions_nhap.csv`

Thêm nút **"📋 Xem SQL nguồn"** phục vụ chứng minh "ô = SQL".

---

## Hướng dẫn mở dashboard để chụp bằng chứng

```powershell
# Mở dashboard trong trình duyệt (không cần server)
Start-Process "d:\hocki1nam4\SRS\BaiLam\dashboard\index.html"
```

Sau đó chụp màn hình:
1. Toàn bộ trang → `evidence/FR-08/screenshot_toan_trang.png`
2. Một ô số + bấm "Xem SQL nguồn" → `evidence/FR-08/screenshot_o_bang_sql_M01.png`
3. Một ô + bấm "Xem công thức" → `evidence/FR-08/screenshot_nfr04_cong_thuc.png`
