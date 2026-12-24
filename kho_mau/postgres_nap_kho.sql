-- Nạp kho mẫu vào PostgreSQL 16 (chạy trong thư mục kho):
--   psql -d kho_e3 -f postgres_schema_marts.sql && psql -d kho_e3 -f postgres_nap_kho.sql
\set ON_ERROR_STOP on
SET client_min_messages = warning;
BEGIN;
TRUNCATE marts.fct_chi_so CASCADE;
TRUNCATE marts.metric_definitions CASCADE;
TRUNCATE marts.err_missing_keys CASCADE;
TRUNCATE marts.fct_can_bo_nam CASCADE;
TRUNCATE marts.fct_nguoi_hoc_nam CASCADE;
TRUNCATE marts.dim_nam_hoc CASCADE;
TRUNCATE marts.dim_chuong_trinh CASCADE;
TRUNCATE marts.dim_nganh CASCADE;
TRUNCATE marts.dim_don_vi CASCADE;
\copy marts.dim_don_vi FROM 'csv/dim_don_vi.csv' CSV HEADER
\copy marts.dim_nganh FROM 'csv/dim_nganh.csv' CSV HEADER
\copy marts.dim_chuong_trinh FROM 'csv/dim_chuong_trinh.csv' CSV HEADER
\copy marts.dim_nam_hoc FROM 'csv/dim_nam_hoc.csv' CSV HEADER
\copy marts.fct_nguoi_hoc_nam FROM 'csv/fct_nguoi_hoc_nam.csv' CSV HEADER
\copy marts.fct_can_bo_nam FROM 'csv/fct_can_bo_nam.csv' CSV HEADER
\copy marts.err_missing_keys FROM 'csv/err_missing_keys.csv' CSV HEADER
\copy marts.metric_definitions FROM 'csv/metric_definitions.csv' CSV HEADER
\copy marts.fct_chi_so FROM 'csv/fct_chi_so.csv' CSV HEADER
COMMIT;
