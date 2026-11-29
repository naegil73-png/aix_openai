# 이름에 a가 포함된 학생을 출력하시오.


import oracledb
import os
from dotenv import load_dotenv

# oracle접속정보 - sql정보를 더블클릭
load_dotenv()
ora_conn = os.getenv('ora_conn')
conn = oracledb.connect(ora_conn)
# print(conn.version)

# 커서연결 - sql명령어 창연결
cursor = conn.cursor()

while True:
        # 실행문
    sql = f"select * from stuscore where name like '%a%'"
    cursor.execute(sql)

    rows = cursor.fetchall()
    print(rows)
cursor.close()
conn.close()
# for row in rows:
#     print(row)

# row 타입 ()
# row = cursor.fetchone()
# print(row)








# 국어, 영어, 수학 점수를 역순정렬하시오.