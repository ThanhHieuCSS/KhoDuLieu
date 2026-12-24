# Bằng chứng FR-07 — Bảng so sánh Harness vs Đáp án

- **Người thực hiện:** Lê Thanh Hiếu (DH52300548)
- **Script:** `BaiLam/harness/compute_metrics.py`
- **Dữ liệu nguồn:** `DU_LIEU_MAU/N18_E3_Kho_du_lieu_kiem_dinh/ban_trich/*.csv`
- **Đáp án đối chiếu:** `DU_LIEU_MAU/N18_E3_Kho_du_lieu_kiem_dinh/dap_an_chi_so.csv`
- **Thời điểm chạy:** 16/11/2026

> ⚠️ Đây là **harness kiểm thử cục bộ** (không phải kho riêng). Không vi phạm NFR-02.  
> SQL logic sẽ được bê sang dbt của nhóm 18 khi schema được công bố.

---

## Kết quả: **18/18 dòng khớp đáp án** ✅

| Mã chỉ số | Năm/Khóa | Chiều | Đáp án | Harness | Chênh lệch | Đạt |
|---|---|---|---:|---:|---:|:---:|
| M01-tong | 2022-2023 | toàn trường | 123 | 123 | 0 | ✅ |
| M02 | 2022-2023 | toàn trường | 47.15 | 47.15 | 0 | ✅ |
| M03 | 2022-2023 | toàn trường | 2 | 2 | 0 | ✅ |
| M01-tong | 2023-2024 | toàn trường | 254 | 254 | 0 | ✅ |
| M02 | 2023-2024 | toàn trường | 50.79 | 50.79 | 0 | ✅ |
| M03 | 2023-2024 | toàn trường | 9 | 9 | 0 | ✅ |
| M01-tong | 2024-2025 | toàn trường | 245 | 245 | 0 | ✅ |
| M02 | 2024-2025 | toàn trường | 50.20 | 50.20 | 0 | ✅ |
| M03 | 2024-2025 | toàn trường | 8 | 8 | 0 | ✅ |
| M01-tong | 2025-2026 | toàn trường | 237 | 237 | 0 | ✅ |
| M02 | 2025-2026 | toàn trường | 51.05 | 51.05 | 0 | ✅ |
| M03 | 2025-2026 | toàn trường | 7 | 7 | 0 | ✅ |
| M04 | khóa 2022 | toàn trường | 10.57 | 10.57 | 0 | ✅ |
| M05 | khóa 2022 | toàn trường | 76.42 | 76.42 | 0 | ✅ |
| M06-tong | 2024-2025 | toàn trường | 60 | 60 | 0 | ✅ |
| M07 | 2024-2025 | toàn trường | 31.67 | 31.67 | 0 | ✅ |
| M06-tong | 2025-2026 | toàn trường | 60 | 60 | 0 | ✅ |
| M07 | 2025-2026 | toàn trường | 31.67 | 31.67 | 0 | ✅ |

---

## Dòng lỗi khóa bị loại (3 dòng)

| ma_nguoi_hoc_bam | ma_nganh | ma_ctdt | nam_hoc | Lý do loại |
|---|---|---|---|---|
| bcb8c86a5bb412b3 | 7489999 | CT-7489999-2022 | 2024-2025 | ma_nganh không có trong dm_nganh |
| 1fa3fb09478dbd74 | 7480201 | CT-KHONG-CO | 2024-2025 | ma_ctdt không có trong dm_chuong_trinh |
| 60395b57aae90015 | 7460101 | CT-7460101-2022 | 2019-2020 | nam_hoc không có trong dm_nam_hoc |

→ Các dòng này thuộc `err_missing_keys` (FR-06 do Hùng xử lý). Hiếu loại khỏi tử số/mẫu số tất cả chỉ số.

---

## Hạn chế cần ghi nhận

| Chỉ số | Hạn chế |
|---|---|
| M06, M07, M08 | `can_bo_nam.csv` chỉ có năm học 2024-2025 và 2025-2026. M06/M07/M08 chỉ tính được 2 năm này. |
| M08 | Cần join dm_nganh → ma_don_vi. Chỉ tính được 2 năm do hạn chế trên. |
| M06 | Tính **toàn bộ cán bộ** (GV + GVC + TG), không lọc theo chức danh, khớp đáp án. |

---

## Idempotency

Script chạy 2 lần liên tiếp:
- Lần 1: 52 dòng trong `fct_chi_so.csv`
- Lần 2: 52 dòng trong `fct_chi_so.csv`

✅ Số dòng bằng nhau → đáp ứng hỗ trợ FR-05.
