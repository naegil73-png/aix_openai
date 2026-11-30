# sql DB에 있는 employees, emprank를 이용해서 직원의 연봉등급을 출력하시오.

import os
import oracledb
from dotenv import load_dotenv

# 1. 불러오기
load_dotenv()
ora_conn = os.getenv('ora_conn')

# 2. db연결
conn = oracledb.connect(ora_conn)
cursor = conn.cursor()

# 3. 쿼리작성실행
# employees,emprank non-equi join를 사용해서\
# 월급의 등급을 출력하시오.
# emp_name,salary,erank,low_salary,high_salry,hire_date
# -- 0-3999     E등급
# -- 4000-6999  D
# -- 7000-9999  C
# -- 10000-11999   B
# -- 12000 - 30000 A등급

sql = ''' select emp_name, emprank, salary from employees, emprank where salary between low_salary and high_salary
'''

cursor.execute(sql)

columns = [col[0] for col in cursor.description]
rows = cursor.fetchall()

row_list = []
for row in rows:
    data = dict(zip(columns,row))
    if data['EMP_NAME'] is not None \
    and hasattr(data['EMP_NAME'],'read'):
        data['EMP_NAME'] = data['EMP_NAME'].read()
    row_list.append(data)
    print(data)

cursor.close()
conn.close()


# sql = '''select emp_name, salary, e_rank2 from employees, salrank2 
#         where salary between low_sal2 and high_sal2 '''
# cursor.execute(sql)

# 4.데이터 정보전달
# rows = cursor.fetchall()
# print(rows)

# # 4-2. 딕셔너리 형태로 변환
# rows = [dict(zip(columns,row)) for row in rows]
# print(rows)

# # return render('index.html',context={'stulist':rows})

# 5.데이터 출력
# for row in rows:
#     print(row[0],row[1],row[2],row[3])
    

#  5-2. insert, update, delete할 경우
# insert - board
# insert - file1
# insert - file2
# insert - file3


# cursor.commit()
# cursor.rollback()

# 6. db정보 닫기
cursor.close()
conn.close()