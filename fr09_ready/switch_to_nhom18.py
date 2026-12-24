"""
switch_to_nhom18.py
===================
Script chuyển dashboard từ harness cục bộ → DB nhóm 18 (FR-09)

Chạy sau khi nhóm 18 xong dbt build và cấp tài khoản:
  1. Điền thông tin vào connection_config.yml (mode: postgres hoặc duckdb_remote)
  2. Chạy: python BaiLam/fr09_ready/switch_to_nhom18.py
  3. Kiểm tra output: BaiLam/harness/fct_chi_so_nhom18.csv
  4. Đối chiếu với harness cũ → lưu evidence/FR-09/

Nếu khớp → rebuild dashboard/index.html với data mới → chụp bằng chứng FR-09.
"""

import os, sys, yaml, pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
SRS  = os.path.abspath(os.path.join(BASE, '..', '..'))
CFG_PATH = os.path.join(BASE, 'connection_config.yml')
OUT_PATH = os.path.join(SRS, 'BaiLam', 'harness', 'fct_chi_so_nhom18.csv')
EV_PATH  = os.path.join(SRS, 'BaiLam', 'evidence', 'FR-09', 'so_sanh_harness_vs_nhom18.csv')

# ── Đọc config ──────────────────────────────────
with open(CFG_PATH, encoding='utf-8') as f:
    cfg = yaml.safe_load(f)

mode = cfg.get('mode', 'harness')
print(f"=== switch_to_nhom18.py | mode={mode} ===\n")

if mode == 'harness':
    print("⚠️  mode=harness — chưa đổi sang nhóm 18.")
    print("   Điền thông tin DB vào connection_config.yml rồi đặt mode=postgres hoặc duckdb_remote.")
    sys.exit(0)

col = cfg['column_map']

# ── PostgreSQL ───────────────────────────────────
if mode == 'postgres':
    try:
        import psycopg2
    except ImportError:
        print("❌ Chưa cài psycopg2. Chạy: pip install psycopg2-binary")
        sys.exit(1)

    pg = cfg['postgres']
    print(f"Kết nối PostgreSQL: {pg['host']}:{pg['port']}/{pg['dbname']}")
    conn = psycopg2.connect(
        host=pg['host'], port=pg['port'], dbname=pg['dbname'],
        user=pg['user'], password=pg['password']
    )
    query = f"""
        SELECT
            {col['ma_chi_so']}         AS ma_chi_so,
            {col['nam_hoc_hoac_khoa']} AS nam_hoc_hoac_khoa,
            {col['chieu']}             AS chieu,
            {col['gia_tri']}           AS gia_tri
        FROM {pg['schema']}.{pg['table_fct_chi_so']}
        ORDER BY ma_chi_so, nam_hoc_hoac_khoa, chieu
    """
    print(f"\nSQL truy vấn:\n{query}")
    df_nhom18 = pd.read_sql(query, conn)
    conn.close()

# ── DuckDB remote ────────────────────────────────
elif mode == 'duckdb_remote':
    try:
        import duckdb
    except ImportError:
        print("❌ Chưa cài duckdb. Chạy: pip install duckdb")
        sys.exit(1)

    dk = cfg['duckdb_remote']
    print(f"Kết nối DuckDB (read-only): {dk['db_path']}")
    con = duckdb.connect(dk['db_path'], read_only=True)
    query = f"""
        SELECT
            {col['ma_chi_so']}         AS ma_chi_so,
            {col['nam_hoc_hoac_khoa']} AS nam_hoc_hoac_khoa,
            {col['chieu']}             AS chieu,
            {col['gia_tri']}           AS gia_tri
        FROM {dk['table_fct_chi_so']}
        ORDER BY ma_chi_so, nam_hoc_hoac_khoa, chieu
    """
    df_nhom18 = con.execute(query).df()
    con.close()

else:
    print(f"❌ mode không hợp lệ: {mode}")
    sys.exit(1)

# ── Lưu kết quả từ nhóm 18 ──────────────────────
df_nhom18.to_csv(OUT_PATH, index=False, encoding='utf-8-sig')
print(f"\n✅ fct_chi_so_nhom18.csv: {len(df_nhom18)} dòng → {OUT_PATH}")

# ── So sánh với harness cũ ───────────────────────
harness_path = os.path.join(SRS, 'BaiLam', 'harness', 'fct_chi_so.csv')
df_harness   = pd.read_csv(harness_path)

merged = df_harness.merge(
    df_nhom18, on=['ma_chi_so','nam_hoc_hoac_khoa','chieu'],
    how='outer', suffixes=('_harness','_nhom18')
)
merged['chenh_lech'] = (merged['gia_tri_nhom18'] - merged['gia_tri_harness']).round(4)
merged['khop']       = merged['chenh_lech'].abs() < 0.015

merged.to_csv(EV_PATH, index=False, encoding='utf-8-sig')
n_khop = merged['khop'].sum()
n_total = len(merged)
print(f"\n=== So sánh harness vs nhóm 18 ===")
print(merged[['ma_chi_so','nam_hoc_hoac_khoa','chieu',
              'gia_tri_harness','gia_tri_nhom18','chenh_lech','khop']].to_string(index=False))
print(f"\nKết quả: {n_khop}/{n_total} dòng khớp nhau")
print(f"→ {EV_PATH}")

if n_khop == n_total:
    print("\n🎉 Toàn bộ khớp! Sẵn sàng rebuild dashboard với data nhóm 18.")
    print("   Bước tiếp: cập nhật index.html, chụp bằng chứng FR-09.")
else:
    diff = merged[~merged['khop']]
    print(f"\n⚠️  {n_total - n_khop} dòng lệch — kiểm tra lại mapping cột hoặc logic tính chỉ số.")
    print(diff[['ma_chi_so','nam_hoc_hoac_khoa','chieu','gia_tri_harness','gia_tri_nhom18']].to_string(index=False))
