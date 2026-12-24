# Giai đoạn 1 — Liệt kê & kiểm tra danh mục chỉ số (bản nháp)

- Đề tài: Kho dữ liệu giáo dục phục vụ kiểm định chất lượng (SRS-TTTN-E3)
- Người thực hiện: Lê Thanh Hiếu (DH52300548)
- Yêu cầu: FR-07 (8–12 chỉ số), tiền đề cho FR-08/FR-09 và NFR-04
- Thời điểm: Tuần 1–2
- Nguồn kiểm tra: `DU_LIEU_MAU/N18_E3_Kho_du_lieu_kiem_dinh/ban_trich/*.csv`
- Trạng thái: NHÁP — sẽ đối chiếu lại với schema nhóm 18 công bố cuối tuần 4

---

## 1. Bảng danh mục chỉ số dự kiến

| Mã | Tên chỉ số | Công thức | Cột/bảng nguồn | Đơn vị | Khả thi | Ghi chú |
|---|---|---|---|---|---|---|
| M01 | Số người học theo ngành, năm học | COUNT(DISTINCT ma_nguoi_hoc_bam) theo ma_nganh, nam_hoc | nguoi_hoc_nam | người | Có | Cột đủ |
| M02 | Tỷ lệ nữ | nữ / tổng người học theo năm học × 100 | nguoi_hoc_nam.gioi_tinh | % | Có | Giá trị: Nam, Nữ |
| M03 | Số người học thôi học theo năm | COUNT trang_thai = thoi_hoc theo nam_hoc | nguoi_hoc_nam.trang_thai | người | Có | Có giá trị thoi_hoc |
| M04 | Tỷ lệ thôi học khóa 2022 (tích lũy) | người khóa 2022 có thoi_hoc / người khóa 2022 × 100 | nguoi_hoc_nam | % | Có | Dùng khoa_tuyen = 2022 |
| M05 | Tỷ lệ tốt nghiệp đúng hạn khóa 2022 | người khóa 2022 tot_nghiep năm 2025-2026 / người khóa 2022 × 100 | nguoi_hoc_nam | % | Có | Có giá trị tot_nghiep |
| M06 | Số giảng viên theo đơn vị, năm học | COUNT(DISTINCT ma_can_bo_bam) theo ma_don_vi, nam_hoc | can_bo_nam | người | Có | Cột đủ |
| M07 | Tỷ lệ giảng viên có học vị tiến sĩ | hoc_vi = TS / tổng × 100 theo năm học | can_bo_nam.hoc_vi | % | Có | Giá trị: CN, ThS, TS |
| M08 | Tỷ lệ người học trên giảng viên theo đơn vị | người học đang học của đơn vị / giảng viên của đơn vị | nguoi_hoc_nam, dm_nganh, can_bo_nam | lần | Có | Cần join qua ma_don_vi; can_bo chỉ có 2024–2026 |
| M09 | Số chương trình đào tạo đang áp dụng | COUNT dm_chuong_trinh có người học trong năm | dm_chuong_trinh, nguoi_hoc_nam | chương trình | Có | Cần join ma_ctdt |
| M10 | Tỷ lệ có việc làm sau tốt nghiệp | Không tính được | (không có) | % | **LOẠI** | Bản trích không có cột việc làm (SRS 2.4) |

**Kết luận:** 9 chỉ số khả thi (M01–M09) đủ điều kiện đưa vào danh sách nghiệm thu; M10 loại bỏ vì thiếu cột nguồn.

---

## 2. Kiểm tra cột nguồn có trong bản trích

| Tệp nguồn | Cột có trong bản trích | Dùng cho chỉ số |
|---|---|---|
| `nguoi_hoc_nam.csv` | ma_nguoi_hoc_bam, ma_nganh, ma_ctdt, nam_hoc, khoa_tuyen, gioi_tinh, trang_thai | M01, M02, M03, M04, M05, M08, M09 |
| `can_bo_nam.csv` | ma_can_bo_bam, ma_don_vi, hoc_vi, chuc_danh, nam_hoc | M06, M07, M08 |
| `dm_nganh.csv` | ma_nganh, ten, ma_don_vi | M01, M08 |
| `dm_chuong_trinh.csv` | ma_ctdt, ma_nganh, nam_ap_dung, so_nam_chuan | M05, M09 |
| `dm_don_vi.csv` | ma_don_vi, ten | M06, M08 |
| `dm_nam_hoc.csv` | nam_hoc, bat_dau, ket_thuc | M01–M09 (chiều năm học) |

Giá trị phân loại quan sát được:
- `nguoi_hoc_nam.trang_thai`: `dang_hoc`, `thoi_hoc`, `tot_nghiep` → đủ cho M03/M04/M05.
- `nguoi_hoc_nam.gioi_tinh`: `Nam`, `Nữ` → đủ cho M02.
- `can_bo_nam.hoc_vi`: `CN`, `ThS`, `TS` → đủ cho M07.
- `can_bo_nam.nam_hoc`: chỉ có `2024-2025`, `2025-2026` → M06/M07 chỉ tính được 2 năm này.

---

## 3. Bất thường dữ liệu cần lưu ý (phục vụ FR-06, không thuộc phần Hiếu)

- `nguoi_hoc_nam.ma_nganh (trong dòng 861)` có `7489999` nhưng **không có** trong `dm_nganh` → dòng thiếu khóa ngành.
- `nguoi_hoc_nam.ma_ctdt (trong dòng 861)` có `CT-7489999-2022` và `CT-KHONG-CO` **không có** trong `dm_chuong_trinh` → dòng thiếu khóa chương trình.
- `nguoi_hoc_nam.nam_hoc` có `2019-2020` nhưng **không có** trong `dm_nam_hoc`.

→ Các dòng này phải rơi vào `err_missing_keys` và không vào bảng chỉ số (FR-06). Hiếu cần biết để loại khỏi tử số/mẫu số khi tính chỉ số.

---

## 4. Việc cần làm tiếp (trước cuối tuần 4)

1. Đối chiếu danh mục M01–M09 với `schema.yml` + ERD do nhóm 18 công bố.
2. Chốt tên cột và kiểu dữ liệu của bảng `fct_chi_so` với Hùng.
3. Chuyển bản nháp này thành `metric_definitions` chính thức ở Giai đoạn 3–4.
