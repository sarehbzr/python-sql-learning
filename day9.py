import sqlite3

conn = sqlite3.connect("test.db")
cursor = conn.cursor()

query= """
select  students.name, 
round(coalesce(avg(grades.grade), 0), 2) as avg_grades 
from students 
left join grades 
on students.id=grades.student_id
group by students.name ;
"""
cursor.execute(query)
results = cursor.fetchall()

print("Student Averages:")

for row in results:
    name, avg = row
    print(f"{name}: {avg}")