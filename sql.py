import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS STUDENT")

cursor.execute("""
CREATE TABLE STUDENT(
    NAME TEXT,
    CLASS TEXT,
    SECTION TEXT
)
""")

cursor.execute(
    "INSERT INTO STUDENT VALUES ('Krish','Data Science','A')"
)

cursor.execute(
    "INSERT INTO STUDENT VALUES ('Darius','Data Science','B')"
)

cursor.execute(
    "INSERT INTO STUDENT VALUES ('Sudhanshu','Devops','C')"
)

cursor.execute(
    "INSERT INTO STUDENT VALUES ('Vikash','Data Science','C')"
)

conn.commit()
conn.close()

print("Table created and data inserted")