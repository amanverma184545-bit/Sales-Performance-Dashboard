import json,base64,zlib,csv
from pathlib import Path
base=Path('powerbi')
report=base/'Sales.Report'
model=base/'Sales.SemanticModel'
def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2),encoding='utf8')
write(base/'Sales.pbip',dict(version='1.0',artifacts=[dict(report=dict(path=report.name))],settings=dict(enableAutoRecovery=True)))
write(report/'definition.pbir',dict(version='4.0',datasetReference=dict(byPath=dict(path='../'+model.name))))
write(model/'definition.pbism',dict(version='1.0',settings={}))
raw=Path('data/clean.csv').read_bytes()
blob=base64.b64encode(zlib.compress(raw)[2:-4]).decode()
names=raw.decode().splitlines()[0].split(',')
cols=[dict(name=n,dataType='decimal' if n=='Sales' else 'string',sourceColumn=n,summarizeBy='none') for n in names]
m='let Source = Csv.Document(Binary.Decompress(Binary.FromText("'+blob+'", BinaryEncoding.Base64), Compression.Deflate),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]), Headers=Table.PromoteHeaders(Source), Typed=Table.TransformColumnTypes(Headers,{{"Sales", Currency.Type}}, "en-US") in Typed'
measures={'Revenue':'SUM(Retail[Sales])','Orders':'DISTINCTCOUNT(Retail[OrderID])','Customers':'DISTINCTCOUNT(Retail[Customer])','Avg order':'DIVIDE([Revenue],[Orders])','Lines':'COUNTROWS(Retail)','Top sales':'IF(RANKX(ALLSELECTED(Retail[Product]),[Revenue],,DESC,Dense)<=10,[Revenue])'}
table=dict(name='Retail',columns=cols,partitions=[dict(name='Retail',mode='import',source=dict(type='m',expression=m))],measures=[dict(name=k,expression=v,formatString='$#,0.00' if k in ['Revenue','Avg order','Top sales'] else '#,0') for k,v in measures.items()])
write(model/'model.bim',dict(name='Sales',compatibilityLevel=1567,model=dict(culture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',tables=[table])))
def schema(t,v):
    return {'$schema':f'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/{t}/{v}/schema.json'}
r=report/'definition'
write(r/'version.json',{**schema('versionMetadata','1.0.0'),'version':'2.0.0'})
write(r/'report.json',{**schema('report','3.3.0'),'themeCollection':{}})
p='ab0123456789abcdef12'
write(r/'pages/pages.json',{**schema('pagesMetadata','1.0.0'),'pageOrder':[p],'activePageName':p})
page=r/'pages'/p
write(page/'page.json',{**schema('page','2.1.0'),'name':p,'displayName':'Sales Performance | Aman Verma','displayOption':'FitToPage','height':800,'width':1400})
def field(n):
    return {'Measure' if n in measures else 'Column':dict(Expression=dict(SourceRef=dict(Entity='Retail')),Property=n)}
def visual(i,t,x,y,w,h,roles,title=None,sort=None):
    name=f'{i:020x}'
    query=dict(queryState={k:dict(projections=[dict(field=field(n),queryRef='Retail.'+n,nativeQueryRef=n,active=j==0) for j,n in enumerate(v)]) for k,v in roles.items()})
    if sort:query['sortDefinition']=dict(sort=[dict(field=field(sort),direction='Ascending' if sort=='Month' else 'Descending')])
    v=dict(visualType=t,query=query,drillFilterOtherVisuals=True)
    if title:v['visualContainerObjects']=dict(title=[dict(properties=dict(show=dict(expr=dict(Literal=dict(Value='true'))),text=dict(expr=dict(Literal=dict(Value="'"+title+"'")))))])
    write(page/'visuals'/name/'visual.json',{**schema('visualContainer','2.12.0'),'name':name,'position':dict(x=x,y=y,width=w,height=h,z=i,tabOrder=i),'visual':v})
for i,k in enumerate(['Year','Region','Category','Segment']):
    visual(i+1,'slicer',10+i*348,5,335,142,dict(Values=[k]))
for i,k in enumerate(list(measures)[:5]):
    visual(i+5,'card',10+i*278,156,265,115,dict(Values=[k]))
visual(10,'lineChart',10,280,810,260,dict(Category=['Month','OrderDate'],Y=['Revenue']),'Monthly revenue | Drill to order date','Month')
visual(11,'barChart',10,550,810,240,dict(Category=['Region'],Y=['Revenue']),'Revenue by region','Revenue')
visual(12,'barChart',830,280,560,510,dict(Category=['Product'],Y=['Top sales']),'Top 10 products by sales','Top sales')
