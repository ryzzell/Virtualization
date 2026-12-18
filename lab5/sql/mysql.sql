SET NAMES utf8mb4;
CREATE TABLE IF NOT EXISTS student_record (
  id INT PRIMARY KEY,
  full_name VARCHAR(100),
  group_code VARCHAR(30)
) DEFAULT CHARACTER SET utf8mb4;
INSERT INTO student_record VALUES (1, 'Луценко Андрій', '6.F2.25-пі-с2')
  ON DUPLICATE KEY UPDATE full_name = VALUES(full_name), group_code = VALUES(group_code);
