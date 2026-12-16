
from sqlalchemy import create_engine, text


class ORMAdapter:


    def __init__(self, database_url):
        self.engine = create_engine(database_url)
        self.connection = self.engine.connect()

        print("Database Connected Successfully!")



    def create(self, sql):
        with self.engine.begin() as conn:
            conn.execute(text(sql))
        print("Data Inserted Successfully!")


    def read(self, sql):
        with self.engine.connect() as conn:
            result = conn.execute(text(sql))
            return result.fetchall()


    def update(self, sql):
        with self.engine.begin() as conn:
            conn.execute(text(sql))
        print("Data Updated Successfully!")



    def delete(self, sql):
        with self.engine.begin() as conn:
            conn.execute(text(sql))
        print("Data Deleted Successfully!")


    def execute_sql(self, sql):
        with self.engine.begin() as conn:
            result = conn.execute(text(sql))
            return result.fetchall() if result.returns_rows else result.rowcount



    def close(self):
        self.connection.close()
        self.engine.dispose()


db = ORMAdapter("sqlite:///student.db")


db.execute_sql("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name VARCHAR(50),
    marks INTEGER
)
""")


db.create("""
INSERT INTO students (id, name, marks)
VALUES (1, 'Rahul', 85)
""")

data = db.read("SELECT * FROM students")
print("Student Records:", data)


db.update("""
UPDATE students
SET marks = 95
WHERE id = 1
""")

db.delete("""
DELETE FROM students
WHERE id = 1
""")

db.close()
