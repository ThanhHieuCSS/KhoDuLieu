-- create_select_user.sql
-- =======================
-- Script tạo tài khoản SELECT-only cho dashboard nhóm 20 (FR-08, NFR-01)
-- Chạy bởi DBA nhóm 18 (Hùng/Quỳnh Anh) trên DB của nhóm 18.
--
-- Mục đích: đảm bảo dashboard KHÔNG THỂ ghi số vào kho (FR-08)
-- Tài khoản chỉ có quyền SELECT trên schema marts / bảng fct_chi_so.

-- ══════════════════════════════════════════════════
-- PostgreSQL (phổ biến với dbt-postgres)
-- ══════════════════════════════════════════════════

-- 1. Tạo user (đặt mật khẩu mạnh, gửi riêng cho Hiếu)
CREATE USER nhom20_readonly WITH PASSWORD 'THAY_MAT_KHAU_O_DAY';

-- 2. Cho phép kết nối vào database
GRANT CONNECT ON DATABASE ten_database_nhom18 TO nhom20_readonly;

-- 3. Cho phép USAGE trên schema chứa fct_chi_so
GRANT USAGE ON SCHEMA marts TO nhom20_readonly;
-- (nếu schema tên khác, sửa 'marts' → tên thực)

-- 4. Chỉ cấp SELECT trên bảng fct_chi_so
GRANT SELECT ON TABLE marts.fct_chi_so TO nhom20_readonly;

-- 5. Nếu muốn cấp SELECT toàn schema (không khuyến khích):
-- GRANT SELECT ON ALL TABLES IN SCHEMA marts TO nhom20_readonly;

-- 6. KHÔNG cấp INSERT, UPDATE, DELETE, TRUNCATE, DROP
--    (không cần lệnh REVOKE vì chưa grant)

-- 7. Kiểm tra sau khi tạo:
-- \du nhom20_readonly
-- \dp marts.fct_chi_so

-- ══════════════════════════════════════════════════
-- Kiểm tra quyền (chạy với tài khoản nhom20_readonly)
-- ══════════════════════════════════════════════════
-- SELECT * FROM marts.fct_chi_so LIMIT 5;   → phải thành công
-- INSERT INTO marts.fct_chi_so VALUES (...);→ phải bị từ chối (permission denied)
-- UPDATE marts.fct_chi_so SET gia_tri=0;    → phải bị từ chối

-- ══════════════════════════════════════════════════
-- DuckDB (nếu nhóm 18 dùng dbt-duckdb)
-- ══════════════════════════════════════════════════
-- DuckDB file-based không có user/password theo chuẩn PostgreSQL.
-- Giải pháp: nhóm 18 chia sẻ file .duckdb ở chế độ READ-ONLY:
--
--   import duckdb
--   con = duckdb.connect('path/to/nhom18.duckdb', read_only=True)
--   con.execute("SELECT * FROM marts.fct_chi_so LIMIT 5").df()
--
-- Dashboard chỉ dùng read_only=True → không thể ghi (FR-08).
