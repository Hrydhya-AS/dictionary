'''import pandas as pd 
data={'stock_price':[100,120,140,160,180],\
      'earnings_per_share':[5,6,7,8,9]}
df=pd.DataFrame(data)
df['PE_Ratio']=df['stock_price']
df['earnings_per_share']
print(df)


import pandas as pd 
data={'weight':[60,70,80,90,100],
      'height':[1.60,1.70,1.75,1.80,1.85]}
df=pd.DataFrame(data)
df['BMI']=df['weight']/(df['height']**2)
def bmi_category(bmi):
    if bmi<18.5:
        return 'underweight'
    elif 18.5<=bmi<24.9:
        return 'normal weight'
    elif 25<=bmi<29.9:
        return 'overweight'
    else: 
        return 'obese'
df['BMI_category']=df['BMI'].apply(bmi_category)
print(df)    



import pandas as pd
data={'timestamp':['2023-01-01 12:00:00',\
                   '2023-02-01 14:30:00','2023-03-01 16:45:00']}
df=pd.DataFrame(data)
df['timestamp']=pd.to_datetime(df['timestamp'])
df['year']=df['timestamp'].dt.year
df['month']=df['timestamp'].dt.month
df['day']=df['timestamp'].dt.day
df['hour']=df['timestamp'].dt.hour
print(df)


import pandas as pd
data={'age':[12,35,45,23,67,89]}
df=pd.DataFrame(data)
bins=[0,18,35,55,100]
labels=['0-18','19-35','36-55','56+']
df['age_group']=pd.cut(df['age'],bins=bins,\
                       labels=labels)
print(df)


import pandas as pd
data={\
    'feature1':[1,3,5,7,9],\
        'feature2':[2,4,6,8,10]\
            }
df=pd.DataFrame(data)
df['feature1_standardized']=(df['feature1']-\
df['feature1'].mean())/df['feature1'].std()
print("original Dataframe:\n",df[['feature1',\
                                  'feature2']])
print("\nDataframe with standardized 'feature1':\n",
df[['feature1','feature1_standardized','feature2']])


import numpy as np
import pandas as pd
data={'value':[1,4,9,16,25]}
df=pd.DataFrame(data)
df['log_value']=np.log(df['value'])
df['log_value']=np.log(df['value']+1)
print(df)'''

import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import linearregression
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
df=pd.read_csv("salary_data.csv")
print (df.head())
x=df[["yearsexperience"]]
y=df["salary"]
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=0)
model=linearregression()
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
mae=mean_absolute_error(y_test,y_pred)
mse=mean_squared_error(y_test,y_pred)
rmse=np.sqrt(mse)
r2=r2_score(y_test,y_pred)
print("mae:",mae)
print("mse:",mse)
print("rmse:",rmse)
print("r2 score:",r2)