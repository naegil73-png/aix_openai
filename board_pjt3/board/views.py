from django.shortcuts import render
import os
from pathlib import Path
from dotenv import load_dotenv
import oracledb
from board.models import Board

here = Path(__file__).resolve()
for i, p in enumerate(here.parents, start=1):
    print(f"{i}번째",p)

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / 'db2' / '.env'
load_dotenv(ENV_FILE)

# ora_conn = f"{os.getenv('ora_id')}/{os.getenv('ora_pw')}/{os.getenv('ora_dsn')}"

def blist(request):
    # conn = oracledb.connect(ora_conn)
    conn = oracledb.connect(
        user = os.getenv('ora_id'),
        password = os.getenv('ora_pw'),
        dsn = os.getenv('ora_dsn')
    )
    cursor = conn.cursor()
    sql = ''' select bno, nickname, btitle, bcontent, bgroup, bstep, bindent, bhit, bdate\
    from board a, member b where a.id=b.id
'''
    cursor.execute(sql)

    columns = [col[0] for col in cursor.description]
    rows = cursor.fetchall()

    row_list = []
    for row in rows:
        data = dict(zip(columns,row))
        if data['BCONTENT'] is not None and \
        hasattr(data["BCONTENT"],'read'):
            data['BCONTENT'] = data['BCONTENT'].read()
        row_list.append(data)

    cursor.close()
    conn.close()
    context = {'blist':row_list}
    return render(request,'blist.html',context)

def blist2(request):
    qs = Board.objects.all()
    context = {'blist2':qs}
    return render(request,'blist2.html',context)