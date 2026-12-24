# FR-09 Ready — Hướng dẫn chuyển dashboard sang DB nhóm 18

**Người thực hiện:** Lê Thanh Hiếu (DH52300548)  
**Yêu cầu:** FR-09 — Dashboard nhóm 20 đọc cùng kho do nhóm 18 tạo

---

## Cấu trúc thư mục

```
BaiLam/fr09_ready/
├── README.md                  ← file này
├── connection_config.yml      ← điền thông tin DB nhóm 18 vào đây
├── create_select_user.sql     ← SQL tạo user SELECT-only (nhờ Hùng chạy)
├── switch_to_nhom18.py        ← script kết nối + so sánh harness vs nhóm 18
└── kich_ban_demo.md           ← kịch bản demo 5 phút cho buổi nghiệm thu
```

---

## 4 bước khi nhóm 18 xong dbt build

### Bước A — Hỏi nhóm 18 (không chặn Bước 1–2 trước)
Thông tin cần hỏi Hùng:

| Thông tin | Dùng cho |
|---|---|
| host + port DB | `connection_config.yml` |
| tên database | `connection_config.yml` |
| schema chứa fct_chi_so | `connection_config.yml` |
| tên cột chính xác trong fct_chi_so | `connection_config.yml → column_map` |
| DBA chạy `create_select_user.sql` | Tạo user nhom20_readonly |

### Bước B — Điền `connection_config.yml`
```yaml
mode: postgres          # đổi từ 'harness'
postgres:
  host:     "192.168.x.x"
  port:     5432
  dbname:   "edu_warehouse"
  user:     "nhom20_readonly"
  password: "..."
  schema:   "marts"
  table_fct_chi_so: "fct_chi_so"
```

### Bước C — Chạy `switch_to_nhom18.py`
```powershell
cd d:\hocki1nam4\SRS
pip install pyyaml psycopg2-binary   # cài lần đầu
python BaiLam/fr09_ready/switch_to_nhom18.py
```
Kiểm tra output: **X/X dòng khớp nhau**.  
File so sánh: `evidence/FR-09/so_sanh_harness_vs_nhom18.csv`

### Bước D — Chụp bằng chứng FR-09
Xem hướng dẫn trong `kich_ban_demo.md` → chụp 5 file ảnh/text vào `evidence/FR-09/`.  
Điền checklist `evidence/FR-09/nghiem_thu_FR09.md`.

---

## Trạng thái hiện tại

| Hạng mục | Trạng thái |
|---|---|
| Harness + fct_chi_so.csv (FR-07) | ✅ 18/18 khớp đáp án |
| Dashboard HTML tĩnh (FR-08) | ✅ 24/24 ô = SQL |
| NFR-04 tra công thức | ✅ Nút trên mỗi chỉ số |
| FR-09 kết nối DB nhóm 18 | ⏳ Chờ Hùng công bố dbt build |
