import sqlite3,csv,json,zlib,base64,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build import clean,pd,data,root
sample=pd.read_csv(data/'train.csv').head(5)
sample.loc[1,'Sales']=-1
sample.loc[2,'Region']=None
sample.loc[3,'Order Date']='2018-02-32'
ok,bad=clean(pd.concat([sample,sample.head(1)],ignore_index=True))
assert len(ok)==2 and len(bad)==4
print('PASS negative, null, invalid date, duplicate')
db=sqlite3.connect(':memory:')
db.execute('pragma foreign_keys=on')
sql=lambda name:(root/'oracle'/name).read_text(encoding='utf-8-sig')
db.executescript(sql('01_schema.sql').replace('500 CHAR','500'))
with (data/'clean.csv').open(encoding='utf8',newline='') as f:
    rows=csv.reader(f)
    next(rows)
    db.executemany('insert into av_stage values(?,?,?,?,?,?,?,?,?,?,?,?,?)',rows)
db.executescript('BEGIN;'+sql('02_load_views.sql'))
result=[db.execute(q).fetchall() for q in sql('03_analysis.sql').split(';') if q.strip()]
print('SQLite cross-check',result[0],result[3],result[-1])
assert result[-1][0][-1]=='PASS'
assert result[0][0][:3]==(9800,4922,793)
for name,idx in [('Month',1),('Product',2)]:
    expected=list(pd.read_csv(data/(name+'.csv')).itertuples(index=False,name=None))
    actual=[(r[0],round(r[1],4)) for r in result[idx]]
    assert expected==actual
    print('PASS',name,len(actual))
model=json.loads((root/'powerbi/Sales.SemanticModel/model.bim').read_text())
m=model['model']['tables'][0]['partitions'][0]['source']['expression']
assert zlib.decompress(base64.b64decode(m.split('"')[1]),-15)==(data/'clean.csv').read_bytes()
print('PASS embedded Power Query data matches CSV byte for byte')
