from pathlib import Path
import pandas as pd
import json, csv
from decimal import Decimal
root=Path(__file__).resolve().parent
data=root/'data'
def clean(df):
    d=df.copy()
    for col in d.select_dtypes(include=['object','str']):
        d[col]=d[col].str.strip().replace('',pd.NA)
    d['Order Date']=pd.to_datetime(d['Order Date'],format='%d/%m/%Y',errors='coerce')
    d['Sales']=pd.to_numeric(d.Sales,errors='coerce')
    bad=d[['Row ID','Order ID','Order Date','Customer ID','Segment','Region','Category','Product Name','Product ID','Sales']].isna().any(axis=1)|(d.Sales<0)
    bad |= (~bad)&d['Row ID'].where(~bad).duplicated()
    return d.loc[~bad].copy(),d.loc[bad]
if __name__=='__main__':
    df=pd.read_csv(data/'train.csv',dtype={'Postal Code':'string'})
    d,reject=clean(df)
    reject.to_csv(data/'rejected.csv',index=False)
    d['Year']=d['Order Date'].dt.year
    d['Month']=d['Order Date'].dt.strftime('%Y-%m')
    d['ProductKey']=d.groupby(['Product ID','Product Name','Category']).ngroup()+1
    fields=['Row ID','Order ID','Order Date','Year','Month','Customer ID','Segment','Region','ProductKey','Product ID','Category','Product Name','Sales']
    d=d[fields]
    d.columns=['Line','OrderID','OrderDate','Year','Month','Customer','Segment','Region','ProductKey','ProductID','Category','Product','Sales']
    d.to_csv(data/'clean.csv',index=False)
    def total(path):
        with path.open(encoding='utf8',newline='') as f:
            return sum(Decimal(r['Sales']) for r in csv.DictReader(f))
    a,b=map(total,[data/'train.csv',data/'clean.csv'])
    print('Source and clean:',len(df),len(d),a,b,'Rejected',len(reject))
    assert abs(a-b)<=a*Decimal('.001')
    print(d.nunique(),d.groupby('OrderID').Customer.nunique().max())
    for col in ['Region','Year','Category','Month','Product']:
        t=d.groupby(col).Sales.sum().sort_values(ascending=False)
        print(t.head(10))
        if col in ['Month','Product']:
            (t.sort_index() if col=='Month' else t.head(10)).round(4).to_csv(data/(col+'.csv'))
    rows=d[['Year','Month','Region','Category','Segment','OrderID','Customer','Product','Sales','OrderDate']].values.tolist()
    (root/'Dashboard.html').write_text((root/'dashboard.template').read_text(encoding='utf8').replace('/*DATA*/',json.dumps(rows,default=str).replace('</','<\\/')),encoding='utf8')
