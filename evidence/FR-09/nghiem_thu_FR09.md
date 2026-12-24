# Checklist nghiệm thu FR-09 — Nhóm 20 (Lê Thanh Hiếu)

> Template này điền sau khi nhóm 18 xong dbt build.  
> Lưu file hoàn chỉnh vào `evidence/FR-09/nghiem_thu_FR09.md`.

---

## Tiêu chí SRS 4.1 cho FR-09

| # | Tiêu chí | Bằng chứng (đường dẫn) | Đạt |
|---|---|---|---|
| 1 | Dashboard nhóm 20 đọc từ **cùng DB** do pipeline nhóm 18 tạo | `evidence/FR-09/screenshot_connection.png` | [ ] |
| 2 | Dashboard hiện đủ 9 chỉ số M01–M09 | `evidence/FR-09/screenshot_dashboard_nhom18.png` | [ ] |
| 3 | Dashboard **không thể sửa số** (tài khoản SELECT-only) | `evidence/FR-09/screenshot_insert_denied.png` | [ ] |
| 4 | Giá trị ô dashboard = SQL trực tiếp lên DB nhóm 18 | `evidence/FR-09/query_truc_tiep.txt` | [ ] |
| 5 | Tra được công thức từ dashboard (NFR-04) | `evidence/FR-08/screenshot_nfr04_cong_thuc.png` | [ ] |
| 6 | Nhóm 20 **không tạo schema/kho riêng** (NFR-02) | Không có file DB riêng trong BaiLam/ | [ ] |

---

## Thông tin DB nhóm 18 (đã đối chiếu từ `kho_kiem_dinh`)

| Thông tin | Giá trị |
|---|---|
| Loại DB | DuckDB (file-based, `read_only=True`) |
| Đường dẫn DB | `D:/hocki1nam4/SRS/kho_kiem_dinh/output/kho_du_lieu/kho_kiem_dinh.duckdb` |
| Schema | `core` |
| Bảng chỉ số | `core.fct_chi_so` (162 dòng) |
| Cột chính | `ma_chi_so`, `ten_chi_so`, `nam_hoc`, `chieu`, `ma_chieu`, `gia_tri` |
| Tài khoản dashboard | `read_only=True` (DuckDB) / `nhom20_readonly` (PostgreSQL) |

---

## Kết quả switch_to_nhom18.py

```
Chưa chạy — điền sau khi có DB nhóm 18
```

Số dòng khớp: `___/___`

---

## Ghi chú demo chung

- Ngày demo: `_______________`
- Thành phần tham dự: `_______________`
- Kết quả: `_______________`
