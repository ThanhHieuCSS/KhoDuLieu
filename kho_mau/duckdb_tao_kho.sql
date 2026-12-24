-- Dựng lại kho DuckDB từ CSV:  duckdb kho_mau.duckdb < duckdb_tao_kho.sql  (chạy trong thư mục kho)
CREATE SCHEMA IF NOT EXISTS marts;
CREATE TABLE marts.dim_don_vi (ma_don_vi VARCHAR PRIMARY KEY, ten VARCHAR NOT NULL);
CREATE TABLE marts.dim_nganh (ma_nganh VARCHAR PRIMARY KEY, ten VARCHAR NOT NULL, ma_don_vi VARCHAR NOT NULL REFERENCES marts.dim_don_vi(ma_don_vi));
CREATE TABLE marts.dim_chuong_trinh (ma_ctdt VARCHAR PRIMARY KEY, ma_nganh VARCHAR NOT NULL REFERENCES marts.dim_nganh(ma_nganh), nam_ap_dung SMALLINT NOT NULL, so_nam_chuan SMALLINT NOT NULL CHECK (so_nam_chuan BETWEEN 1 AND 7));
CREATE TABLE marts.dim_nam_hoc (nam_hoc VARCHAR PRIMARY KEY, bat_dau DATE NOT NULL, ket_thuc DATE NOT NULL);
CREATE TABLE marts.fct_nguoi_hoc_nam (ma_nguoi_hoc_bam VARCHAR NOT NULL, nam_hoc VARCHAR NOT NULL REFERENCES marts.dim_nam_hoc(nam_hoc), ma_ctdt VARCHAR NOT NULL REFERENCES marts.dim_chuong_trinh(ma_ctdt), ma_nganh VARCHAR NOT NULL REFERENCES marts.dim_nganh(ma_nganh), khoa_tuyen SMALLINT NOT NULL, gioi_tinh VARCHAR NOT NULL CHECK (gioi_tinh IN ('Nam','Nữ')), trang_thai VARCHAR NOT NULL CHECK (trang_thai IN ('dang_hoc','tot_nghiep','thoi_hoc','bao_luu')), PRIMARY KEY (ma_nguoi_hoc_bam, nam_hoc));
CREATE TABLE marts.fct_can_bo_nam (ma_can_bo_bam VARCHAR NOT NULL, nam_hoc VARCHAR NOT NULL REFERENCES marts.dim_nam_hoc(nam_hoc), ma_don_vi VARCHAR NOT NULL REFERENCES marts.dim_don_vi(ma_don_vi), hoc_vi VARCHAR NOT NULL CHECK (hoc_vi IN ('TS','ThS','CN')), chuc_danh VARCHAR NOT NULL, PRIMARY KEY (ma_can_bo_bam, nam_hoc));
CREATE TABLE marts.err_missing_keys (ma_nguoi_hoc_bam VARCHAR NOT NULL, nam_hoc VARCHAR, ma_nganh VARCHAR, ma_ctdt VARCHAR, loi VARCHAR NOT NULL);
CREATE TABLE marts.metric_definitions (ma VARCHAR PRIMARY KEY, ten VARCHAR NOT NULL, cong_thuc VARCHAR NOT NULL, cot_nguon VARCHAR NOT NULL, don_vi_tinh VARCHAR NOT NULL, nghiem_thu BOOLEAN NOT NULL DEFAULT true);
CREATE TABLE marts.fct_chi_so (ma_chi_so VARCHAR NOT NULL REFERENCES marts.metric_definitions(ma), ky VARCHAR NOT NULL, chieu VARCHAR NOT NULL DEFAULT 'toàn trường', gia_tri DECIMAL(12,2) NOT NULL, PRIMARY KEY (ma_chi_so, ky, chieu));

INSERT INTO marts.dim_don_vi SELECT * FROM read_csv('csv/dim_don_vi.csv', header=true, auto_detect=true);
INSERT INTO marts.dim_nganh SELECT * FROM read_csv('csv/dim_nganh.csv', header=true, auto_detect=true);
INSERT INTO marts.dim_chuong_trinh SELECT * FROM read_csv('csv/dim_chuong_trinh.csv', header=true, auto_detect=true);
INSERT INTO marts.dim_nam_hoc SELECT * FROM read_csv('csv/dim_nam_hoc.csv', header=true, auto_detect=true);
INSERT INTO marts.fct_nguoi_hoc_nam SELECT * FROM read_csv('csv/fct_nguoi_hoc_nam.csv', header=true, auto_detect=true);
INSERT INTO marts.fct_can_bo_nam SELECT * FROM read_csv('csv/fct_can_bo_nam.csv', header=true, auto_detect=true);
INSERT INTO marts.err_missing_keys SELECT * FROM read_csv('csv/err_missing_keys.csv', header=true, auto_detect=true);
INSERT INTO marts.metric_definitions SELECT * FROM read_csv('csv/metric_definitions.csv', header=true, auto_detect=true);
INSERT INTO marts.fct_chi_so SELECT * FROM read_csv('csv/fct_chi_so.csv', header=true, auto_detect=true);
