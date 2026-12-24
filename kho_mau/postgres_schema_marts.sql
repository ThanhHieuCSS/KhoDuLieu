-- Lược đồ CSDL đề tài N18 — sinh từ đặc tả trong HD_CSDL_N18. Hệ quản trị: PostgreSQL 16
CREATE SCHEMA IF NOT EXISTS marts;
CREATE SCHEMA IF NOT EXISTS raw;

-- Bản trích người học × năm (IF-01)
CREATE TABLE raw.nguoi_hoc_nam (
    ma_nguoi_hoc_bam       char(16) NOT NULL,
    ma_nganh               text,
    ma_ctdt                text,
    nam_hoc                text,
    khoa_tuyen             integer,
    gioi_tinh              text,
    trang_thai             text
);
COMMENT ON TABLE raw.nguoi_hoc_nam IS 'Bản trích người học × năm — IF-01';

-- Bản trích cán bộ × năm (IF-01)
CREATE TABLE raw.can_bo_nam (
    ma_can_bo_bam          char(16) NOT NULL,
    ma_don_vi              text,
    hoc_vi                 text,
    chuc_danh              text,
    nam_hoc                text
);
COMMENT ON TABLE raw.can_bo_nam IS 'Bản trích cán bộ × năm — IF-01';

-- Chiều đơn vị (FR-01)
CREATE TABLE marts.dim_don_vi (
    ma_don_vi              varchar(10) PRIMARY KEY,
    ten                    text NOT NULL
);
COMMENT ON TABLE marts.dim_don_vi IS 'Chiều đơn vị — FR-01';

-- Chiều ngành (FR-01)
CREATE TABLE marts.dim_nganh (
    ma_nganh               varchar(10) PRIMARY KEY,
    ten                    text NOT NULL,
    ma_don_vi              varchar(10) NOT NULL REFERENCES marts.dim_don_vi(ma_don_vi)
);
CREATE INDEX ix_dim_nganh_ma_don_vi ON marts.dim_nganh (ma_don_vi);
COMMENT ON TABLE marts.dim_nganh IS 'Chiều ngành — FR-01';

-- Chiều chương trình (FR-01)
CREATE TABLE marts.dim_chuong_trinh (
    ma_ctdt                varchar(20) PRIMARY KEY,
    ma_nganh               varchar(10) NOT NULL REFERENCES marts.dim_nganh(ma_nganh),
    nam_ap_dung            smallint NOT NULL,
    so_nam_chuan           smallint NOT NULL CHECK (so_nam_chuan BETWEEN 1 AND 7)
);
CREATE INDEX ix_dim_chuong_trinh_ma_nganh ON marts.dim_chuong_trinh (ma_nganh);
COMMENT ON TABLE marts.dim_chuong_trinh IS 'Chiều chương trình — FR-01';

-- Chiều năm học (FR-01)
CREATE TABLE marts.dim_nam_hoc (
    nam_hoc                char(9) PRIMARY KEY CHECK (nam_hoc ~ '^[0-9]{4}-[0-9]{4}$'),
    bat_dau                date NOT NULL,
    ket_thuc               date NOT NULL
);
COMMENT ON TABLE marts.dim_nam_hoc IS 'Chiều năm học — FR-01';

-- Sự kiện người học × năm học (FR-01)
CREATE TABLE marts.fct_nguoi_hoc_nam (
    ma_nguoi_hoc_bam       char(16) NOT NULL,
    nam_hoc                char(9) NOT NULL REFERENCES marts.dim_nam_hoc(nam_hoc),
    ma_ctdt                varchar(20) NOT NULL REFERENCES marts.dim_chuong_trinh(ma_ctdt),
    ma_nganh               varchar(10) NOT NULL REFERENCES marts.dim_nganh(ma_nganh),
    khoa_tuyen             smallint NOT NULL,
    gioi_tinh              varchar(5) NOT NULL CHECK (gioi_tinh IN ('Nam','Nữ')),
    trang_thai             varchar(12) NOT NULL CHECK (trang_thai IN ('dang_hoc','tot_nghiep','thoi_hoc','bao_luu')),
    PRIMARY KEY (ma_nguoi_hoc_bam, nam_hoc)
);
CREATE INDEX ix_fct_nguoi_hoc_nam_nam_hoc ON marts.fct_nguoi_hoc_nam (nam_hoc);
CREATE INDEX ix_fct_nguoi_hoc_nam_ma_ctdt ON marts.fct_nguoi_hoc_nam (ma_ctdt);
CREATE INDEX ix_fct_nguoi_hoc_nam_ma_nganh ON marts.fct_nguoi_hoc_nam (ma_nganh);
COMMENT ON TABLE marts.fct_nguoi_hoc_nam IS 'Sự kiện người học × năm học — FR-01';

-- Sự kiện cán bộ × năm học (FR-01)
CREATE TABLE marts.fct_can_bo_nam (
    ma_can_bo_bam          char(16) NOT NULL,
    nam_hoc                char(9) NOT NULL REFERENCES marts.dim_nam_hoc(nam_hoc),
    ma_don_vi              varchar(10) NOT NULL REFERENCES marts.dim_don_vi(ma_don_vi),
    hoc_vi                 varchar(5) NOT NULL CHECK (hoc_vi IN ('TS','ThS','CN')),
    chuc_danh              varchar(5) NOT NULL,
    PRIMARY KEY (ma_can_bo_bam, nam_hoc)
);
CREATE INDEX ix_fct_can_bo_nam_nam_hoc ON marts.fct_can_bo_nam (nam_hoc);
CREATE INDEX ix_fct_can_bo_nam_ma_don_vi ON marts.fct_can_bo_nam (ma_don_vi);
COMMENT ON TABLE marts.fct_can_bo_nam IS 'Sự kiện cán bộ × năm học — FR-01';

-- Dòng thiếu khóa (FR-06)
CREATE TABLE marts.err_missing_keys (
    ma_nguoi_hoc_bam       char(16) NOT NULL,
    nam_hoc                text,
    ma_nganh               text,
    ma_ctdt                text,
    loi                    varchar(30) NOT NULL
);
COMMENT ON TABLE marts.err_missing_keys IS 'Dòng thiếu khóa — FR-06';

-- Định nghĩa chỉ số (FR-07)
CREATE TABLE marts.metric_definitions (
    ma                     varchar(10) PRIMARY KEY,
    ten                    text NOT NULL,
    cong_thuc              text NOT NULL,
    cot_nguon              text NOT NULL,
    don_vi_tinh            varchar(20) NOT NULL,
    nghiem_thu             boolean NOT NULL DEFAULT true
);
COMMENT ON TABLE marts.metric_definitions IS 'Định nghĩa chỉ số — FR-07';

-- Giá trị chỉ số (FR-07, FR-08)
CREATE TABLE marts.fct_chi_so (
    ma_chi_so              varchar(10) NOT NULL REFERENCES marts.metric_definitions(ma),
    ky                     varchar(20) NOT NULL,
    chieu                  varchar(60) NOT NULL DEFAULT 'toàn trường',
    gia_tri                numeric(12,2) NOT NULL,
    PRIMARY KEY (ma_chi_so, ky, chieu)
);
COMMENT ON TABLE marts.fct_chi_so IS 'Giá trị chỉ số — FR-07, FR-08';
COMMENT ON COLUMN marts.fct_chi_so.ky IS 'Năm học hoặc ''khóa 2022''';


