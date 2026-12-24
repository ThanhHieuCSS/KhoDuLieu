# Bài làm thực tập — Lê Thanh Hiếu (DH52300548)

- **Đề tài:** Kho dữ liệu giáo dục phục vụ kiểm định chất lượng (`SRS-TTTN-E3`)
- **Phạm vi phụ trách (Nhóm 20):** `FR-07`, `FR-08`, `FR-09`, `NFR-04`
- **Công nghệ sử dụng:** Python (`pandas`), CSV, Dashboard HTML/JS tĩnh (chỉ đọc)

---

## Cấu trúc thư mục `BaiLam/`

```text
BaiLam/
├── README.md                              ← Tài liệu tổng quan (file này)
├── danh_sach_chi_so_nhap.md               ← Danh mục 9 chỉ số khả thi M01–M09 & loại M10 (FR-07)
├── metric_definitions_nhap.csv            ← Định nghĩa công thức, cột nguồn, đơn vị tính
├── harness/
│   ├── compute_metrics.py                 ← Script Python tính M01–M09, loại 3 dòng lỗi khóa
│   ├── fct_chi_so.csv                     ← Bảng chỉ số đầu ra (52 dòng)
│   └── so_sanh_dap_an.csv                 ← Đối chiếu kết quả với đáp án giảng viên (18/18 khớp)
├── dashboard/
│   ├── index.html                         ← Dashboard chỉ đọc (FR-08) + tra công thức (NFR-04)
│   └── validate_dashboard_vs_sql.py       ← Kiểm chứng 24/24 ô dashboard = SQL trực tiếp
├── fr09_ready/                            ← Cấu hình & kịch bản sẵn sàng kết nối kho nhóm 18 (FR-09)
│   ├── connection_config.yml
│   ├── create_select_user.sql
│   ├── switch_to_nhom18.py
│   └── kich_ban_demo.md
└── evidence/
    ├── nghiem_thu.md                      ← Bảng tự kiểm nghiệm thu tổng hợp (SRS 4.1)
    ├── FR-07/                             ← Bằng chứng FR-07 (bang_so_sanh.md, ly_do_loai_M10.md, idempotency.txt)
    ├── FR-08/                             ← Bằng chứng FR-08 (bang_chung_o_bang_sql.md, o_bang_sql.csv)
    └── FR-09/                             ← Checklist nghiệm thu FR-09
```

---

## Kết quả đạt được

| Yêu cầu | Kết quả | Chi tiết |
|---|---|---|
| **FR-07** | ✅ Đạt | Tính đủ 9 chỉ số `M01–M09` (loại `M10` do thiếu cột nguồn), loại 3 dòng lỗi khóa, khớp **18/18** đáp án giảng viên, chạy lại 2 lần cho kết quả giống hệt (52 dòng). |
| **FR-08** | ✅ Đạt | Dashboard HTML tĩnh chỉ đọc (không có ô nhập/sửa số), kiểm chứng **24/24 ô = truy vấn SQL trực tiếp**. |
| **NFR-04** | ✅ Đạt | Mỗi chỉ số trên dashboard có nút **"🔍 Xem công thức (NFR-04)"** hiển thị công thức, cột nguồn và đơn vị tính. |
| **FR-09** | ✅ Sẵn sàng | Chạy độc lập trên dữ liệu chuẩn theo chỉ đạo giảng viên; đồng thời đã cấu hình sẵn `fr09_ready/connection_config.yml` trỏ tới `kho_kiem_dinh.duckdb` (`core.fct_chi_so`) của nhóm 18. |

---

## Hướng dẫn chạy lại để kiểm chứng

```powershell
cd d:\hocki1nam4\SRS

# 1. Tính lại chỉ số và đối chiếu đáp án (FR-07)
python BaiLam/harness/compute_metrics.py

# 2. Kiểm chứng giá trị dashboard = SQL trực tiếp (FR-08)
python BaiLam/dashboard/validate_dashboard_vs_sql.py

# 3. Mở dashboard trên trình duyệt (FR-08, NFR-04)
Start-Process "d:\hocki1nam4\SRS\BaiLam\dashboard\index.html"
```
