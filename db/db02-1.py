# kor+eng+math/3 평균 80점 이상인 사람을 출력하시오.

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

sql = ''' select name, kor, eng, math, (kor+eng+math) total, (kor+eng+math)/3 avg from stuscore where (kor+eng+math)/3>=80
'''
cursor.execute(sql)


columns = [col[0] for col in cursor.description]
rows = cursor.fetchall()

kor_index = columns.index('KOR')
eng_index = columns.index('ENG')
math_index = columns.index('MATH')

for row in rows:
    avg = (row[kor_index]+row[eng_index]+row[math_index])/3
    print(row)

cursor.close()
conn.close()
# for row in rows:
#     print(row)

# row 타입 ()
# row = cursor.fetchone()
# print(row)







# 국어, 영어, 수학 점수를 역순정렬하시오.