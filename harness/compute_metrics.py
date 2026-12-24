"""
compute_metrics.py
==================
Harness kiểm thử cục bộ — FR-07 (Lê Thanh Hiếu, DH52300548)

Mục đích:
  Tính M01–M09 từ 6 file ban_trich/*.csv bằng pandas.
  Xuất fct_chi_so.csv và so_sanh_dap_an.csv.

⚠️  Đây là harness kiểm thử, KHÔNG phải kho dữ liệu riêng (không vi phạm NFR-02).
    SQL logic sẽ được bê sang dbt của nhóm 18 khi schema được công bố.

Chạy:
  cd d:\hocki1nam4\SRS
  python BaiLam/harness/compute_metrics.py
"""

import os
import pandas as pd

# ────────────────────────────────────────────────
# 0. Đường dẫn
# ────────────────────────────────────────────────
BASE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE, '..'))
KHO_MAU_CSV = os.path.join(PROJECT_ROOT, 'kho_mau', 'csv')
DAP_AN_PATH = os.path.join(PROJECT_ROOT, 'DU_LIEU_MAU', 'N18_E3_Kho_du_lieu_kiem_dinh', 'dap_an_chi_so.csv')
OUT_FCT     = os.path.join(BASE, 'fct_chi_so.csv')
OUT_SS      = os.path.join(BASE, 'so_sanh_dap_an.csv')

# ────────────────────────────────────────────────
# 1. Đọc dữ liệu từ kho mẫu Nhóm 18 (kho_mau/csv)
# ────────────────────────────────────────────────
print("=== [1] Đọc dữ liệu từ kho_mau/csv ===")
nh  = pd.read_csv(os.path.join(KHO_MAU_CSV, 'fct_nguoi_hoc_nam.csv'), dtype=str)
cb  = pd.read_csv(os.path.join(KHO_MAU_CSV, 'fct_can_bo_nam.csv'),    dtype=str)
ng  = pd.read_csv(os.path.join(KHO_MAU_CSV, 'dim_nganh.csv'),         dtype=str)
ct  = pd.read_csv(os.path.join(KHO_MAU_CSV, 'dim_chuong_trinh.csv'),  dtype=str)
dv  = pd.read_csv(os.path.join(KHO_MAU_CSV, 'dim_don_vi.csv'),        dtype=str)
nh_raw = nh.shape[0]
print(f"  nguoi_hoc_nam : {nh_raw} dòng")
print(f"  can_bo_nam    : {cb.shape[0]} dòng")

# ────────────────────────────────────────────────
# 2. Lọc dòng lỗi khóa (phát hiện ở Giai đoạn 1)
# ────────────────────────────────────────────────
print("\n=== [2] Lọc dòng lỗi khóa ===")
mask_bad = (
    (nh['ma_nganh'] == '7489999') |
    (nh['ma_ctdt'].isin(['CT-KHONG-CO', 'CT-7489999-2022'])) |
    (nh['nam_hoc'] == '2019-2020')
)
bad_rows = nh[mask_bad]
print(f"  Dòng lỗi khóa bị loại: {len(bad_rows)}")
print(bad_rows[['ma_nguoi_hoc_bam','ma_nganh','ma_ctdt','nam_hoc']].to_string(index=False))

nh_s = nh[~mask_bad].copy()   # dữ liệu sạch
print(f"  Dòng sạch còn lại    : {len(nh_s)}")

# ────────────────────────────────────────────────
# 3. Tính chỉ số M01–M09
# ────────────────────────────────────────────────
print("\n=== [3] Tính chỉ số ===")
rows = []   # mỗi phần tử: dict(ma_chi_so, nam_hoc_hoac_khoa, chieu, gia_tri)

def add(ma, ky, chieu, val):
    rows.append({'ma_chi_so': ma, 'nam_hoc_hoac_khoa': ky,
                 'chieu': chieu, 'gia_tri': round(float(val), 2)})

# ── M01: Số người học theo ngành, năm học ──────
# Chiều theo ngành + năm học
m01_nganh = (nh_s.groupby(['ma_nganh', 'nam_hoc'])['ma_nguoi_hoc_bam']
               .nunique().reset_index(name='so_nguoi'))
m01_nganh = m01_nganh.merge(ng[['ma_nganh','ten']], on='ma_nganh', how='left')
for _, r in m01_nganh.iterrows():
    add('M01', r['nam_hoc'], r['ten'], r['so_nguoi'])

# Chiều toàn trường (tổng)
m01_tong = nh_s.groupby('nam_hoc')['ma_nguoi_hoc_bam'].nunique()
for ky, val in m01_tong.items():
    add('M01-tong', ky, 'toàn trường', val)

print(f"  M01 : {len([r for r in rows if r['ma_chi_so'].startswith('M01')])} dòng")

# ── M02: Tỷ lệ nữ theo năm học ────────────────
nu  = nh_s[nh_s['gioi_tinh'] == 'Nữ'].groupby('nam_hoc')['ma_nguoi_hoc_bam'].nunique()
tong = nh_s.groupby('nam_hoc')['ma_nguoi_hoc_bam'].nunique()
m02 = (nu / tong * 100).dropna()
for ky, val in m02.items():
    add('M02', ky, 'toàn trường', round(val, 2))

print(f"  M02 : {len([r for r in rows if r['ma_chi_so']=='M02'])} dòng")

# ── M03: Số người học thôi học theo năm ───────
m03 = (nh_s[nh_s['trang_thai'] == 'thoi_hoc']
         .groupby('nam_hoc')['ma_nguoi_hoc_bam'].nunique())
for ky, val in m03.items():
    add('M03', ky, 'toàn trường', val)

print(f"  M03 : {len([r for r in rows if r['ma_chi_so']=='M03'])} dòng")

# ── M04: Tỷ lệ thôi học tích lũy khóa 2022 ───
# Người khóa 2022 (xuất hiện ít nhất một lần với khoa_tuyen=2022)
# Nếu một sinh viên có bất kỳ dòng nào trang_thai=thoi_hoc → tính là thôi học
khoa22 = nh_s[nh_s['khoa_tuyen'] == '2022']
tong22 = khoa22['ma_nguoi_hoc_bam'].nunique()
thoi22 = (khoa22[khoa22['trang_thai'] == 'thoi_hoc']['ma_nguoi_hoc_bam'].nunique())
m04_val = thoi22 / tong22 * 100
add('M04', 'khóa 2022', 'toàn trường', round(m04_val, 2))
print(f"  M04 : khóa 2022 → tổng={tong22}, thôi_học={thoi22}, tỷ_lệ={m04_val:.2f}%")

# ── M05: Tỷ lệ tốt nghiệp đúng hạn khóa 2022 ─
# Đúng hạn = tốt nghiệp trong năm học 2025-2026 (năm 4, so_nam_chuan=4, nhập 2022)
totn22 = khoa22[
    (khoa22['trang_thai'] == 'tot_nghiep') &
    (khoa22['nam_hoc'] == '2025-2026')
]['ma_nguoi_hoc_bam'].nunique()
m05_val = totn22 / tong22 * 100
add('M05', 'khóa 2022', 'toàn trường', round(m05_val, 2))
print(f"  M05 : khóa 2022 → tổng={tong22}, tốt_nghiệp_đúng_hạn={totn22}, tỷ_lệ={m05_val:.2f}%")

# ── M06: Số cán bộ (GV + GVC + TG) theo đơn vị, năm học ──
# Đáp án tính toàn bộ cán bộ (không lọc chuc_danh)
gv = cb   # dùng toàn bộ cán bộ cho M06, M07, M08
m06_dv = (gv.groupby(['ma_don_vi', 'nam_hoc'])['ma_can_bo_bam']
            .nunique().reset_index(name='so_gv'))
m06_dv = m06_dv.merge(dv[['ma_don_vi','ten']], on='ma_don_vi', how='left')
for _, r in m06_dv.iterrows():
    add('M06', r['nam_hoc'], r['ten'], r['so_gv'])

# Tổng toàn trường
m06_tong = gv.groupby('nam_hoc')['ma_can_bo_bam'].nunique()
for ky, val in m06_tong.items():
    add('M06-tong', ky, 'toàn trường', val)

print(f"  M06 : {len([r for r in rows if r['ma_chi_so'].startswith('M06')])} dòng")

# ── M07: Tỷ lệ GV có học vị TS theo năm học ──
ts  = gv[gv['hoc_vi'] == 'TS'].groupby('nam_hoc')['ma_can_bo_bam'].nunique()
tgv = gv.groupby('nam_hoc')['ma_can_bo_bam'].nunique()
m07 = (ts / tgv * 100).dropna()
for ky, val in m07.items():
    add('M07', ky, 'toàn trường', round(val, 2))

print(f"  M07 : {len([r for r in rows if r['ma_chi_so']=='M07'])} dòng")

# ── M08: Tỷ lệ người học / giảng viên theo đơn vị ──
# Người học đang học (trang_thai = dang_hoc) → join dm_nganh để lấy ma_don_vi
# Giảng viên (chuc_danh = GV) theo cùng ma_don_vi và năm học
# Giới hạn: can_bo chỉ có 2024-2025 và 2025-2026
nh_dh = nh_s[nh_s['trang_thai'] == 'dang_hoc'].copy()
nh_dh = nh_dh.merge(ng[['ma_nganh', 'ma_don_vi']], on='ma_nganh', how='left')

nh_dv = (nh_dh[nh_dh['nam_hoc'].isin(['2024-2025', '2025-2026'])]
           .groupby(['ma_don_vi', 'nam_hoc'])['ma_nguoi_hoc_bam']
           .nunique().reset_index(name='so_nh'))

gv_dv = (gv[gv['nam_hoc'].isin(['2024-2025', '2025-2026'])]
           .groupby(['ma_don_vi', 'nam_hoc'])['ma_can_bo_bam']
           .nunique().reset_index(name='so_gv'))

m08 = nh_dv.merge(gv_dv, on=['ma_don_vi', 'nam_hoc'], how='inner')
m08 = m08.merge(dv[['ma_don_vi', 'ten']], on='ma_don_vi', how='left')
m08['ty_le'] = (m08['so_nh'] / m08['so_gv']).round(2)

for _, r in m08.iterrows():
    add('M08', r['nam_hoc'], r['ten'], r['ty_le'])

# Toàn trường
m08_toan = (nh_dh[nh_dh['nam_hoc'].isin(['2024-2025', '2025-2026'])]
              .groupby('nam_hoc')['ma_nguoi_hoc_bam'].nunique())
gv_toan  = gv[gv['nam_hoc'].isin(['2024-2025', '2025-2026'])].groupby('nam_hoc')['ma_can_bo_bam'].nunique()
for ky in m08_toan.index:
    if ky in gv_toan.index:
        add('M08-tong', ky, 'toàn trường', round(m08_toan[ky] / gv_toan[ky], 2))

print(f"  M08 : {len([r for r in rows if r['ma_chi_so'].startswith('M08')])} dòng (chỉ 2024-2026, hạn chế can_bo)")

# ── M09: Số chương trình đào tạo đang áp dụng ─
# CTDT đang áp dụng = có ít nhất 1 người học với trang_thai=dang_hoc trong năm đó
m09 = (nh_s[nh_s['trang_thai'] == 'dang_hoc']
         .groupby('nam_hoc')['ma_ctdt'].nunique())
for ky, val in m09.items():
    add('M09', ky, 'toàn trường', val)

print(f"  M09 : {len([r for r in rows if r['ma_chi_so']=='M09'])} dòng")

# ────────────────────────────────────────────────
# 4. Xuất fct_chi_so.csv
# ────────────────────────────────────────────────
fct = pd.DataFrame(rows)
fct = fct.sort_values(['ma_chi_so', 'nam_hoc_hoac_khoa', 'chieu']).reset_index(drop=True)
fct.to_csv(OUT_FCT, index=False, encoding='utf-8-sig')
print(f"\n=== [4] Xuất fct_chi_so.csv ===")
print(f"  {len(fct)} dòng → {OUT_FCT}")

# ────────────────────────────────────────────────
# 5. Đối chiếu với dap_an_chi_so.csv
# ────────────────────────────────────────────────
print("\n=== [5] Đối chiếu dap_an_chi_so.csv ===")
if os.path.exists(DAP_AN_PATH):
    dap_an = pd.read_csv(DAP_AN_PATH, dtype={'gia_tri': float})
else:
    print(f"  Bỏ qua đối chiếu (không tìm thấy {DAP_AN_PATH})")
    raise SystemExit(0)
dap_an.columns = [c.strip() for c in dap_an.columns]

# Normalize chieu để so khớp (strip whitespace)
dap_an['chieu'] = dap_an['chieu'].str.strip()
fct['chieu']    = fct['chieu'].str.strip()

merged = dap_an.merge(
    fct[['ma_chi_so','nam_hoc_hoac_khoa','chieu','gia_tri']],
    on=['ma_chi_so','nam_hoc_hoac_khoa','chieu'],
    how='left',
    suffixes=('_dap_an','_harness')
)
merged['chenh_lech'] = (merged['gia_tri_harness'] - merged['gia_tri_dap_an']).round(4)
merged['dat']        = merged['chenh_lech'].abs() < 0.015   # dung sai 0.015

# In bảng so sánh
print(merged[['ma_chi_so','nam_hoc_hoac_khoa','chieu',
              'gia_tri_dap_an','gia_tri_harness','chenh_lech','dat']].to_string(index=False))

n_dat  = merged['dat'].sum()
n_tong = len(merged)
print(f"\n  Kết quả: {n_dat}/{n_tong} dòng khớp đáp án")

merged.to_csv(OUT_SS, index=False, encoding='utf-8-sig')
print(f"  → {OUT_SS}")

# ────────────────────────────────────────────────
# 6. Idempotency check
# ────────────────────────────────────────────────
print(f"\n=== [6] Idempotency ===")
print(f"  Số dòng fct_chi_so.csv lần này: {len(fct)}")
print(f"  (Chạy lại script, số dòng phải bằng {len(fct)})")

print("\n✅ compute_metrics.py hoàn thành.")
