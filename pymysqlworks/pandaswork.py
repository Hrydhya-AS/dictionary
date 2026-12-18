#import pandas
#print("hello")

#import pandas as pd
'''import numpy as np
from scipy.stats import skew,kurtosis
def descriptive_statistics(df,column):
    mean=df[column].mean()
    median=df[column].median()
    mode=df[column].mode()[0]
    varience=df[column].var()
    std_dev=df[column].std()
    data_range=df[column].max()-df[column].min()
    min_value=df[column].min()
    max_value=df[column].max()
    skewness=skew(df[column])
    kurt=kurtosis(df[column],  fisher=True)
    percentiles=[\
        df[column].quantile(0.25),\
        df[column].quantile(0.50),\
        df[column].quantile(0.75),\
            ]
    statistics={\
        'mean':mean,\
        'median':median,\
        'mode':mode,\
        'variance':varience,\
        'standard deviation':std_dev,\
        'range':data_range,\
        'min':min_value,\
        'max':max_value,\
        'skewness':skewness,\
        'kurtosis':kurt,\
        '25th percenile':percentiles[0],\
        '50th percenile(median)':percentiles[1],\
        '75th percentile':percentiles[2],\
    }
    return pd.Series(statistics)   
d={'name':pd.Series(['tom','james','ricky',\
        'vin','steve','smith','jack','lee','david',\
        'gasper','betna','andres']),
    'age':pd.Series([25,26,25,23,30,29,23,34,\
          40,30,51,46]),
    'rating':pd.Series([4.23,3.24,3.98,2.56,3.20,4.6,\
            3.8,3.78,2.98,4.80,4.10,3.65])}            
fd=pd.DataFrame(d)
age_statistics=descriptive_statistics(fd,'age')
print(age_statistics)



data={'column1':[10,20,30,40,100,200,300,500,1000]}
df=pd.DataFrame(data)
q1=df['column1'].quantile(0.25)
q3=df['column1'].quantile(0.75)
IQR=q3-q1
lower_bound=q1-1.5*IQR
upper_bound=q3+1.5*IQR
df_no_outliers=df[(df['column1']>=lower_bound & \
(df['column1']<=upper_bound)]
print(df_no_outliers)



import numpy as np
df=pd.DataFrame(np.random.randn(4,3),columns=\
   ['col1','col2','col3'])
print(df)
for row_index,row in df.iterrows():
    print("row index:",row_index)
    print("row")
    print(row)

import numpy as np
df=pd.DataFrame(np.random.randn(4,3),columns=\
    ['col1','col2','col3'])
print(df)
for row in df.itertuples():
    print(row)

import numpy as np 
unsorted_df=pd.DataFrame(np.random.randn(10,2),\
            index=[1,4,6,2,3,5,9,8,0,7],\
            columns=['col2','col1'])
print(unsorted_df)


import numpy as np 
unsorted_df=pd.DataFrame(np.random.randn(10,2),\
            index=[1,4,6,2,3,5,9,8,0,7],\
            columns=['col2','col1'])
sorted_df=unsorted_df.sort_index(ascending=False)
print(sorted_df)


import numpy as np 
unsorted_df=pd.DataFrame(np.random.randn(10,2),\
            index=[1,4,6,2,3,5,9,8,0,7],\
            columns=['col2','col1'])
sorted_df=unsorted_df.sort_index(axis=1)
print(sorted_df)

import numpy as np 
unsorted_df=pd.DataFrame({'col1':[2,1,1,1],\
                          'col2':[1,3,2,4]})
print(unsorted_df)
sorted_df=unsorted_df.sort_values(by='col1')
print(sorted_df)



import numpy as np 
unsorted_df=pd.DataFrame({'col1':[2,1,1,1],\
                          'col2':[1,3,2,4]})
print(unsorted_df)
sorted_df=unsorted_df.sort_values(by=['col1','col2'])
print(sorted_df)


import numpy as np
s=pd.Series(['tom','william rick','john',\
             'albert'])'''

#dataframe
'''df=pd.DataFrame({'name':['rachel','monica','phoebe','ross','sai','joey'],\
                'age':[30,35,37,33,34,30],\
                'salary':[1000000,93000,88000,12000,94000,95000],\
                'job':['designer','chef','masus','palentology',\
                'it','artist']})
print(df)



df=pd.DataFrame({'name':['rachel','monica','phoebe','ross','sai','joey'],\
                'age':[30,35,37,33,34,30],\
                'salary':[1000000,93000,88000,12000,94000,95000],\
                'job':['designer','chef','masus','palentology',\
                'it','artist']})
print(df.loc[(df['salary']>=10000)&
      (df['age']<40)&\
        (df['job'].str.startwith('d')),\
            ['name','job']])

import numpy as np
df=pd.DataFrame({'name':['rachel','monica','phoebe','ross','sai','joey'],\
                'age':[30,35,37,33,34,30],\
                'salary':[1000000,93000,88000,12000,94000,95000],\
                'job':['designer','chef','masus','palentology',\
                'it','artist']})
filtered_values=np.where((df['salary']>=10000)&\
                        (df['age']<40)&\
                        (df['job'].str.startswith('d')))
print(df.loc[filtered_values])


import numpy as np
df=pd.DataFrame({'name':['rachel','monica','phoebe','ross','sai','joey'],\
                'age':[30,35,37,33,34,30],\
                'salary':[1000000,93000,88000,12000,94000,95000],\
                'job':['designer','chef','masus','palentology',\
                'it','artist']})
print(df.query('salary <=10000& \
               age<40& \
               job.str.startswith("d").values'))


import numpy as np
df=pd.DataFrame({'name':['rachel','monica','phoebe','ross','sai','joey'],\
                'age':[30,35,37,33,34,30],\
                'salary':[1000000,93000,88000,12000,94000,95000],\
                'job':['designer','chef','masus','palentology',\
                'it','artist']})
job_list=['designer','artist']
filtered_df=df[df['job'].isin(job_list)]
print(filtered_df)


import numpy as np
df=pd.DataFrame({'name':['rachel','monica','phoebe','ross','sai','joey'],\
                'age':[30,35,37,33,34,30],\
                'salary':[1000000,93000,88000,12000,94000,95000],\
                'job':['designer','chef','masus','palentology',\
                'it','artist']})
filtered_df=df.filter(items=['name','age'])
print(filtered_df)

import numpy as np
df=pd.DataFrame({'name':['rachel','monica','phoebe','ross','sai','joey'],\
                'age':[30,35,37,33,34,30],\
                'salary':[1000000,93000,88000,12000,94000,95000],\
                'job':['designer','chef','masus','palentology',\
                'it','artist']})
filtered_df=df.filter(like='a',axis=1)
print(filtered_df)

left=pd.DataFrame({
    'id':[1,2,3,4,5],
    'name':['alex','amy','allen','ayoung','alln'],
    'subject_id':['sub1','sub2','sub4','sub6','sub5']})
right=pd.DataFrame({
    'id':[1,2,3,4,5],\
    'name':['billy','brain','bran','brcts','betty'],\
    'subject_id':['sub1','sub2','sub4','sub6','sub5']})
print(left)
print(right)


one=pd.DataFrame({
    'id':[1,2,3,4,5],
    'name':['alex','amy','allen','ayoung','alln'],
    'subject_id':['sub1','sub2','sub4','sub6','sub5']})
two=pd.DataFrame({
    'id':[1,2,3,4,5],\
    'name':['billy','brain','bran','brcts','betty'],\
    'subject_id':['sub1','sub2','sub4','sub6','sub5']})
index=[1,2,3,4,5]
print(pd.concat([one,two],axis=1))'''



#creating a new column d by adding existing column b and c 
'''df=pd.DataFrame({"a":[2,3],"b":[4,5],"c":[6,7]})
print('original Dataframe')
print(df)
def foo(row):
    return row["b"]+row["c"]
df["d"]=df.apply(foo,axis=1)
print('modified Dataframe')
print(df)

#create a new colum d by multiplying 2 with column a
df=pd.DataFrame({"a":[2,3],"b":[4,5],"c":[6,7]})
print('original Dataframe')
print(df)
def foo(row):
    return (row*2)
df["d"]=df["a"].apply(foo)
print('modified Dataframe')
print(df)

df=pd.DataFrame({"a":[2,3],"b":[4,5],"c":[6,7]})
print('original Dataframe')
print(df)
df["d"]=df.apply(lambda row:row["b"]+row["c"],axis=1)
print('modified Dataframe')
print(df)'''

#reading a csv file
#df=pd.read_csv(r'pymysqlworks\data.csv')
#print(df)

#reading an excel file
#df=pd.read_excel('excel_data.xlsx',engine='openpyxl')
#print(df.head())

#df=pd.read_excel('file_example_XLS_50.xls',sheet_name='Sheet1')
#print(df.head())

'''import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="hrydhya906116",
    database="energy"
)
import pandas as pd
query="select *from production limit 5"
df1=pd.read_sql(query,mydb)
df2=df1[['date','source','production']]
print('original data')
print(df1)
print('data with column filtered')
print(df2)'''


#import pandas as pd
#df=pd.read_csv('dirtydata.csv')
#print(df.to_string())

import pandas as pd 
#df=pd.read_csv('dirtydata.csv')
'''print(df.isnull().sum())
print(df.isnull().sum().sum())

#drop empty set 
new_df=df.dropna()
print(new_df.to_string())

#remove all rows as null value
df.dropna(inplace=True)
print(df.to_string())

#clening data of wrong format
data={'A':[1,2,3,4],'B':['1','2','3','4']}
df=pd.DataFrame(data)
print(df.dtypes)
df['B']=df['B'].astype(int)
print(df.dtypes)

#convert data into crt format
df=pd.read_csv('dirtydata.csv')
print(df['Date'].dtype)
df['Date']=pd.to_datetime(df['Date'])
print(df['Date'].dtype)


for x in df.index:
    if df.loc[x,"Duration"]>120:
        df.loc[x,"Duration"]=120
print(df)

import numpy as np
df1=pd.DataFrame(np.random.randn(6,3),columns=['A1','B2','C3'])
print(df1)
df1.columns=df1.columns.str.replace(r'\d+','',regex=True)
print(df1)




data={
    'gender':['m','f','f','m','f','m','m'],
    'height':[172,171,169,173,170,175,178]
}
df_sample=pd.DataFrame(data)
df_sample
f_filter=df_sample['gender']=='f'
print(df_sample[f_filter])
m_filter=df_sample['gender']=='m'
print(df_sample[m_filter])
f_avg=df_sample[f_filter]['height'].mean()
m_avg=df_sample[m_filter]['height'].mean()
print(f_avg,m_avg)
df_output=pd.DataFrame({'gender':['f','m'],'height':
[f_avg,m_avg]})
print(df_output)



ipl_data={'team':['riders','riders','devils','devils','kings','kings','kings','riders','royals','riders'],
          'rank':[1,2,2,3,3,4,1,1,2,4],
          'year':
        [2014,2015,2014,2015,2014,2015,2016,2017,2016,2017],
          'points':[876,789,863,673,741,812,756,788,694,701]}
df=pd.DataFrame(ipl_data)
print(df)

ipl_data={'team':['riders','riders','devils','devils','kings','kings','kings','riders','royals','riders'],
          'rank':[1,2,2,3,3,4,1,1,2,4],
          'year':
        [2014,2015,2014,2015,2014,2015,2016,2017,2016,2017],
          'points':[876,789,863,673,741,812,756,788,694,701]}
df=pd.DataFrame(ipl_data)
print(df.groupbby('team'))


ipl_data={'team':['riders','riders','devils','devils','kings','kings','kings','riders','royals','riders'],
          'rank':[1,2,2,3,3,4,1,1,2,4],
          'year':
        [2014,2015,2014,2015,2014,2015,2016,2017,2016,2017],
          'points':[876,789,863,673,741,812,756,788,694,701]}
df=pd.DataFrame(ipl_data)
print(df.groupby(['team','year']).groups)'''


'''ipl_data={'team':['riders','riders','devils','devils','kings','kings','kings','riders','royals','riders'],
          'rank':[1,2,2,3,3,4,1,1,2,4],
          'year':
        [2014,2015,2014,2015,2014,2015,2016,2017,2016,2017],
          'points':[876,789,863,673,741,812,756,788,694,701]}
df=pd.DataFrame(ipl_data)
df.groupby("team").agg(\
avg_points=("points","mean"),\
    max_points=("points","max")\
        )

print(df.groupby("team").agg(\
avg_points=("points","mean"),\
    max_points=("points","max")\
        ))'''

'''import pandas as pd 
data ={'unemployment_rate':[6.1,5.8,5.7,5.8,5.6,5.5,5.3,5.2,5.2],
       'stock_index_price':[1500,1520,1525,1523,1515,1545,1560,1555,1565]
       }
df=pd.DataFrame(data,columns=['unemployment_rate','stock_index_price'])
print(df)'''

import pandas as pd 
import matplotlib.pyplot as plt 
data ={'task': [300,500,700]}
df=pd.DataFrame(data,columns=['task'],index=['tasks pending','tasks ongoing','task completed'])
df.plot.pie(y='tasks'figsize=(5,5),autopct='%1.1f%%',startangle=90)
plt.show()


