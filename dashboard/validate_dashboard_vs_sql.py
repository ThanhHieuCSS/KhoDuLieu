"""
validate_dashboard_vs_sql.py
============================
Bằng chứng FR-08: "giá trị ô dashboard = kết quả SQL trực tiếp"

Script này tái tính M01–M09 bằng pandas query (mô phỏng SQL),
so từng ô với fct_chi_so.csv, và xuất bảng bằng chứng.

Chạy:
  cd d:\hocki1nam4\SRS
  python BaiLam/dashboard/validate_dashboard_vs_sql.py
"""

import os, pandas as pd

BASE     = os.path.dirname(os.path.abspath(__file__))
SRS      = os.path.abspath(os.path.join(BASE, '..', '..'))
BAN_TRICH = os.path.join(SRS, 'DU_LIEU_MAU', 'N18_E3_Kho_du_lieu_kiem_dinh', 'ban_trich')
FCT_PATH  = os.path.join(SRS, 'BaiLam', 'harness', 'fct_chi_so.csv')
OUT_PATH  = os.path.join(SRS, 'BaiLam', 'evidence', 'FR-08', 'o_bang_sql.csv')

# ── Đọc & lọc ───────────────────────────────────
nh = pd.read_csv(os.path.join(BAN_TRICH, 'nguoi_hoc_nam.csv'), dtype=str)
cb = pd.read_csv(os.path.join(BAN_TRICH, 'can_bo_nam.csv'),    dtype=str)
ng = pd.read_csv(os.path.join(BAN_TRICH, 'dm_nganh.csv'),       dtype=str)
dv = pd.read_csv(os.path.join(BAN_TRICH, 'dm_don_vi.csv'),      dtype=str)

nh_s = nh[~(
    (nh['ma_nganh'] == '7489999') |
    (nh['ma_ctdt'].isin(['CT-KHONG-CO', 'CT-7489999-2022'])) |
    (nh['nam_hoc'] == '2019-2020')
)].copy()

fct = pd.read_csv(FCT_PATH)
results = []  # list of evidence rows

def check(ma, ky, chieu, sql_desc, sql_val):
    """So sánh giá trị SQL trực tiếp vs giá trị trong fct_chi_so."""
    dash_row = fct[(fct['ma_chi_so']==ma) &
                   (fct['nam_hoc_hoac_khoa']==ky) &
                   (fct['chieu'].str.strip()==str(chieu).strip())]
    dash_val = round(float(dash_row['gia_tri'].iloc[0]), 2) if len(dash_row) else None
    sql_val_r = round(float(sql_val), 2)
    match = abs(sql_val_r - (dash_val or 0)) < 0.015
    results.append({
        'ma_chi_so': ma,
        'nam_hoc_hoac_khoa': ky,
        'chieu': chieu,
        'sql_query_mo_ta': sql_desc,
        'gia_tri_sql': sql_val_r,
        'gia_tri_dashboard': dash_val,
        'khop': '✅' if match else '❌'
    })

print("=== Validate Dashboard vs SQL ===\n")

# ── M01-tong ──
for ky in nh_s['nam_hoc'].unique():
    v = nh_s[nh_s['nam_hoc']==ky]['ma_nguoi_hoc_bam'].nunique()
    check('M01-tong', ky, 'toàn trường',
          f"COUNT(DISTINCT ma_nguoi_hoc_bam) WHERE nam_hoc='{ky}'", v)

# ── M02 ──
for ky in nh_s['nam_hoc'].unique():
    sub = nh_s[nh_s['nam_hoc']==ky]
    v = sub[sub['gioi_tinh']=='Nữ']['ma_nguoi_hoc_bam'].nunique() / sub['ma_nguoi_hoc_bam'].nunique() * 100
    check('M02', ky, 'toàn trường',
          f"nu/tong*100 WHERE nam_hoc='{ky}'", round(v,2))

# ── M03 ──
for ky in nh_s['nam_hoc'].unique():
    v = nh_s[(nh_s['nam_hoc']==ky)&(nh_s['trang_thai']=='thoi_hoc')]['ma_nguoi_hoc_bam'].nunique()
    check('M03', ky, 'toàn trường',
          f"COUNT thoi_hoc WHERE nam_hoc='{ky}'", v)

# ── M04 ──
k22 = nh_s[nh_s['khoa_tuyen']=='2022']
tong22 = k22['ma_nguoi_hoc_bam'].nunique()
thoi22 = k22[k22['trang_thai']=='thoi_hoc']['ma_nguoi_hoc_bam'].nunique()
check('M04','khóa 2022','toàn trường','thoi/tong*100 khoa_tuyen=2022', round(thoi22/tong22*100,2))

# ── M05 ──
totn22 = k22[(k22['trang_thai']=='tot_nghiep')&(k22['nam_hoc']=='2025-2026')]['ma_nguoi_hoc_bam'].nunique()
check('M05','khóa 2022','toàn trường','totn_2025-2026/tong*100 khoa=2022', round(totn22/tong22*100,2))

# ── M06-tong ──
for ky in cb['nam_hoc'].unique():
    v = cb[cb['nam_hoc']==ky]['ma_can_bo_bam'].nunique()
    check('M06-tong', ky, 'toàn trường', f"COUNT(DISTINCT ma_can_bo_bam) nam_hoc='{ky}'", v)

# ── M07 ──
for ky in cb['nam_hoc'].unique():
    sub = cb[cb['nam_hoc']==ky]
    v = sub[sub['hoc_vi']=='TS']['ma_can_bo_bam'].nunique() / sub['ma_can_bo_bam'].nunique() * 100
    check('M07', ky, 'toàn trường', f"TS/tong*100 nam_hoc='{ky}'", round(v,2))

# ── M08-tong ──
nh_dh = nh_s[nh_s['trang_thai']=='dang_hoc'].merge(ng[['ma_nganh','ma_don_vi']], on='ma_nganh', how='left')
for ky in ['2024-2025','2025-2026']:
    so_nh = nh_dh[nh_dh['nam_hoc']==ky]['ma_nguoi_hoc_bam'].nunique()
    so_gv = cb[cb['nam_hoc']==ky]['ma_can_bo_bam'].nunique()
    v = round(so_nh/so_gv, 2)
    check('M08-tong', ky, 'toàn trường', f"nh_dang_hoc/can_bo nam_hoc='{ky}'", v)

# ── M09 ──
for ky in nh_s['nam_hoc'].unique():
    v = nh_s[(nh_s['nam_hoc']==ky)&(nh_s['trang_thai']=='dang_hoc')]['ma_ctdt'].nunique()
    check('M09', ky, 'toàn trường', f"COUNT(DISTINCT ma_ctdt) dang_hoc nam_hoc='{ky}'", v)

# ── Xuất kết quả ──
df = pd.DataFrame(results)
df.to_csv(OUT_PATH, index=False, encoding='utf-8-sig')

n_pass = (df['khop']=='✅').sum()
n_total = len(df)
print(df[['ma_chi_so','nam_hoc_hoac_khoa','chieu','gia_tri_sql','gia_tri_dashboard','khop']].to_string(index=False))
print(f"\n✅ Kết quả: {n_pass}/{n_total} ô dashboard = SQL trực tiếp")
print(f"→ {OUT_PATH}")
