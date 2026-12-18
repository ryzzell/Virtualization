CREATE TABLE IF NOT EXISTS student_record (
  id INTEGER PRIMARY KEY,
  full_name VARCHAR(100),
  group_code VARCHAR(30)
);
INSERT INTO student_record VALUES (1, 'Луценко Андрій', '6.F2.25-пі-с2')
  ON CONFLICT (id) DO NOTHING;
