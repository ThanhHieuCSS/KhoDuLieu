# Bảng tự kiểm nghiệm thu — Phần việc Lê Thanh Hiếu (DH52300548)

- **Đề tài:** Kho dữ liệu giáo dục phục vụ kiểm định chất lượng (SRS-TTTN-E3)
- **Phạm vi phụ trách:** FR-07, FR-08, FR-09, NFR-04 (Nhóm 20)
- **Kho dùng chung (Nhóm 18):** `kho_kiem_dinh/output/kho_du_lieu/kho_kiem_dinh.duckdb` (`core.fct_chi_so`, 162 dòng)

---

## Bảng tổng hợp bằng chứng (SRS 4.1)

| Mã YC | Nội dung yêu cầu | Trạng thái | Bằng chứng đã có | Ghi chú / Còn thiếu |
|---|---|---|---|---|
| **FR-07** | Danh mục 8–12 chỉ số khả thi, có công thức & kiểm tra cột nguồn | ✅ Đạt | `BaiLam/danh_sach_chi_so_nhap.md`<br>`BaiLam/metric_definitions_nhap.csv`<br>`BaiLam/evidence/FR-07/bang_so_sanh.md` (18/18 khớp đáp án)<br>`BaiLam/evidence/FR-07/ly_do_loai_M10.md`<br>`BaiLam/evidence/FR-07/idempotency.txt` | Đã đối chiếu khớp với `core.fct_chi_so` của nhóm 18 (9 chỉ số M01–M09, loại M10). |
| **FR-08** | Dashboard chỉ đọc, hiện đủ số, giá trị ô = truy vấn SQL trực tiếp | ✅ Đạt | `BaiLam/dashboard/index.html`<br>`BaiLam/dashboard/validate_dashboard_vs_sql.py`<br>`BaiLam/evidence/FR-08/bang_chung_o_bang_sql.md` (24/24 ô = SQL)<br>`BaiLam/evidence/FR-08/o_bang_sql.csv` | Còn thiếu: 3 ảnh chụp màn hình dashboard (`screenshot_*.png`). |
| **FR-09** | Dashboard nhóm 20 đọc cùng kho do pipeline nhóm 18 tạo (không dựng kho riêng) | ✅ Sẵn sàng | `BaiLam/fr09_ready/connection_config.yml` (đã trỏ `kho_kiem_dinh.duckdb`, `core.fct_chi_so`)<br>`BaiLam/fr09_ready/create_select_user.sql`<br>`BaiLam/fr09_ready/switch_to_nhom18.py`<br>`BaiLam/fr09_ready/kich_ban_demo.md`<br>`BaiLam/evidence/FR-09/nghiem_thu_FR09.md` | Cần cài `pip install duckdb` (hoặc chạy bằng Python môi trường nhóm 18) để chạy `switch_to_nhom18.py` xuất `so_sanh_harness_vs_nhom18.csv` và chụp ảnh demo chung. |
| **NFR-04** | Tra được công thức tính từ dashboard | ✅ Đạt | Nút **"🔍 Xem công thức (NFR-04)"** trên từng chỉ số trong `BaiLam/dashboard/index.html` | Còn thiếu: ảnh chụp màn hình lúc mở công thức (`screenshot_nfr04_cong_thuc.png`). |
