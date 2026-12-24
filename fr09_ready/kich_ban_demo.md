# Kịch bản demo FR-09 — Dashboard nhóm 20 đọc kho nhóm 18

- **Người trình bày:** Lê Thanh Hiếu (DH52300548)
- **Yêu cầu:** FR-09 (một kho chung), FR-08 (dashboard chỉ đọc), NFR-04 (tra công thức)
- **Điều kiện tiên quyết:** Hùng (nhóm 18) đã chạy `dbt build` thành công, bảng `fct_chi_so` đã có số.

---

## Trước buổi demo (checklist chuẩn bị)

- [ ] Nhận host/port/dbname + tài khoản `nhom20_readonly` từ Hùng
- [ ] Điền vào `connection_config.yml` (mode: postgres hoặc duckdb_remote)
- [ ] Chạy `switch_to_nhom18.py` → kiểm tra `so_sanh_harness_vs_nhom18.csv` khớp 100%
- [ ] Rebuild `dashboard/index.html` với data từ DB nhóm 18
- [ ] Chụp 3 ảnh bằng chứng → `evidence/FR-09/`
- [ ] Kiểm tra: thử INSERT vào DB → phải bị từ chối

---

## Kịch bản demo (5 phút)

### Phần 1 — Giới thiệu kiến trúc (30 giây)
> *"Dashboard nhóm 20 không tự tạo kho. Toàn bộ số liệu được đọc từ bảng `fct_chi_so` trong DB do pipeline dbt nhóm 18 tạo ra — đây là FR-09: một kho chung."*

Chỉ vào sơ đồ:
```
Pipeline nhóm 18 (dbt build)
  → fct_chi_so trong DB nhóm 18
      → Dashboard nhóm 20 (SELECT-only)
```

### Phần 2 — Minh chứng chỉ đọc FR-08 (1 phút)
1. Mở `dashboard/index.html` trong trình duyệt.
2. Chỉ vào banner đỏ: **"Tài khoản chỉ đọc (SELECT-only)"**.
3. Mở DevTools → Network → chỉ có GET, không có POST/PUT/DELETE.
4. Nếu giảng viên hỏi: *"Thử chạy INSERT → DB báo permission denied"* (chạy sẵn terminal).

```sql
-- Thử ghi → phải thất bại
INSERT INTO marts.fct_chi_so VALUES ('M99','2025-2026','test',999);
-- ERROR: permission denied for table fct_chi_so
```

### Phần 3 — Minh chứng NFR-04 tra công thức (1 phút)
1. Trỏ vào chỉ số **M07** trên dashboard.
2. Bấm **"🔍 Xem công thức"** → panel hiện ra: `hoc_vi = TS / tổng × 100`.
3. Nói: *"Từ dashboard có thể tra ngay công thức tính, cột nguồn, đơn vị — đáp ứng NFR-04."*

### Phần 4 — Minh chứng "ô = SQL" FR-08 (1,5 phút)
1. Bấm **"📋 Xem SQL nguồn"** bên cạnh M07.
2. Hiện SQL:
   ```sql
   SELECT ROUND(COUNT(DISTINCT CASE WHEN hoc_vi='TS' THEN ma_can_bo_bam END)*100.0
          / COUNT(DISTINCT ma_can_bo_bam), 2)
   FROM can_bo_nam WHERE nam_hoc='2024-2025'
   ```
3. Mở terminal, chạy truy vấn trực tiếp lên DB nhóm 18:
   ```bash
   psql -h HOST -U nhom20_readonly -d DBNAME -c "
   SELECT ROUND(COUNT(DISTINCT CASE WHEN hoc_vi='TS' THEN ma_can_bo_bam END)*100.0
          / COUNT(DISTINCT ma_can_bo_bam), 2) AS gia_tri
   FROM marts.fct_chi_so WHERE ma_chi_so='M07' AND nam_hoc_hoac_khoa='2024-2025';
   "
   ```
4. Kết quả terminal = số trên dashboard (31.67) → bằng chứng "ô = SQL".

### Phần 5 — Kết luận (30 giây)
> *"Như vậy FR-07 (9 chỉ số M01–M09), FR-08 (dashboard chỉ đọc, ô = SQL),  
> FR-09 (dashboard đọc từ kho nhóm 18, không có kho riêng), NFR-04 (tra công thức)  
> đều có bằng chứng. Mời giảng viên kiểm tra."*

---

## Bằng chứng cần chụp cho FR-09

| File | Nội dung |
|---|---|
| `evidence/FR-09/screenshot_connection.png` | Màn hình kết nối dashboard → DB nhóm 18 |
| `evidence/FR-09/screenshot_insert_denied.png` | Terminal: INSERT bị từ chối |
| `evidence/FR-09/screenshot_dashboard_nhom18.png` | Dashboard hiển thị số từ DB nhóm 18 |
| `evidence/FR-09/so_sanh_harness_vs_nhom18.csv` | Output `switch_to_nhom18.py` — 100% khớp |
| `evidence/FR-09/query_truc_tiep.txt` | Terminal: query SQL trực tiếp lên DB nhóm 18 |

---

## Sơ đồ kiến trúc FR-09

```
ban_trich/*.csv
      │
      ▼ (dbt build — nhóm 18)
  DB nhóm 18
  └── schema: marts
      └── bảng: fct_chi_so
              │
              ▼ (SELECT-only, nhom20_readonly)
        Dashboard nhóm 20
        └── index.html
            ├── 9 chỉ số M01–M09
            ├── 🔍 Xem công thức (NFR-04)
            └── 📋 Xem SQL nguồn (FR-08)
```

> ⚠️ Nhóm 20 **không tạo schema riêng**. `fct_chi_so` do pipeline nhóm 18 tạo và duy trì (FR-09, NFR-02).
