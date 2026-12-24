# Lý do loại M10 — Tỷ lệ có việc làm sau tốt nghiệp

- **Người thực hiện:** Lê Thanh Hiếu (DH52300548)
- **Căn cứ:** SRS mục 2.4; phát hiện ở Giai đoạn 1 (tuần 1–2)

---

## Quyết định: KHÔNG đưa M10 vào danh sách nghiệm thu

**Mã chỉ số:** M10  
**Tên:** Tỷ lệ có việc làm sau tốt nghiệp  
**Công thức dự kiến:** số SV có việc làm sau tốt nghiệp / tổng SV tốt nghiệp × 100

### Lý do loại

Bản trích dữ liệu thực tập (`ban_trich/nguoi_hoc_nam.csv`) **không có cột** chứa thông tin việc làm sau tốt nghiệp.

Các cột hiện có trong `nguoi_hoc_nam.csv`:
```
ma_nguoi_hoc_bam, ma_nganh, ma_ctdt, nam_hoc, khoa_tuyen, gioi_tinh, trang_thai
```

Cột `trang_thai` chỉ nhận giá trị: `dang_hoc`, `thoi_hoc`, `tot_nghiep` — không có thông tin việc làm.

### Kết luận

M10 không thể tính từ dữ liệu hiện có → **loại khỏi danh sách nghiệm thu** theo quy tắc kiểm tra cột nguồn (Giai đoạn 1).

M10 **không xuất hiện** trong `fct_chi_so.csv`.
