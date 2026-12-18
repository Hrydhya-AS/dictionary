"""import pandas as pd
import numpy as np
from sklearn import metrics

col_names = ['pregnant','glucose','bp','skin','insulin',
             'bmi','pedigree','age','label']

df = pd.read_csv(
    "Logistic_Regression_pima-indians-diabetes.csv",
    header=None,
    names=col_names
)

print(df)

# Separate features and target
feature_cols = ['pregnant','glucose','bp','skin',
                'insulin','bmi','pedigree','age']

X = df[feature_cols]
y = df.label

# Split the dataset
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.5, random_state=0
)

# Train Logistic Regression
from sklearn.linear_model import LogisticRegression

logreg = LogisticRegression(solver='lbfgs', max_iter=1000)

logreg.fit(X_train, y_train)

# Prediction on test data
y_pred = logreg.predict(X_test)

print("Accuracy:", metrics.accuracy_score(y_test, y_pred))

# Predict for a new patient
new_data = pd.DataFrame(
    [[6,148,72,35,0,33.6,0.627,50]],
    columns=feature_cols
)

y_pred = logreg.predict(new_data)

print('Predicted Class:',
      'Diabetic' if y_pred[0] == 1 else 'Not Diabetic')



import numpy as nm
import matplotlib.pyplot as mtp
import pandas as pd
from sklearn.metrics import accuracy_score
df=pd.read_csv(r"C:\\smec\\workspace\\pymysqlworks\\User_Data.csv")
print(df)
X=df.iloc[:,[2,3]].values
y=df.iloc[:,4]
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=0)
from sklearn.preprocessing import StandardScaler
st_x=StandardScaler()
x_train=st_x.fit_transform(x_train)
x_test=st_x.transform(x_test)
from sklearn.neighbors import KNeighborsClassifier
classifier=KNeighborsClassifier(n_neighbors=5,metric='minkowski',p=2)
classifier.fit(x_train,y_train)
y_pred=classifier.predict(x_test)
accuracy=accuracy_score(y_test,y_pred)
print('Accuracy:%.2f' % (accuracy*100))
y_pred=classifier.predict(x_test)
from sklearn import metrics
print("Accuracy:",metrics.accuracy_score(y_test,y_pred))
from sklearn.preprocessing import StandardScaler
X=[[35,20000]]
X_transformed=st_x.transform(X)
y_pred=classifier.predict(X_transformed)
print('Predicted Class:', 'Purchased' if y_pred[0]==1 else 'Not purchased')



import numpy as nm
import matplotlib.pyplot as mtp
import pandas as pd
from sklearn.metrics import accuracy_score
df=pd.read_csv(r"C:\\smec\\workspace\\pymysqlworks\\User_Data.csv")
print(df)
X=df.iloc[:,[2,3]].values
y=df.iloc[:,4]
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=0)
from sklearn.preprocessing import StandardScaler
st_x=StandardScaler()
x_train=st_x.fit_transform(x_train)
x_test=st_x.transform(x_test)
from sklearn.svm import SVC
classifier=SVC(kernel='linear')
classifier.fit(x_train,y_train)
y_pred=classifier.predict(x_test)
accuracy=accuracy_score(y_test,y_pred)
print('Accuracy:%.2f' % (accuracy*100))
test=[[37,25000]]
test=st_x.transform(test)
y_pred_2=classifier.predict(test)
print(y_pred_2)


import numpy as nm
import matplotlib.pyplot as mtp
import pandas as pd
from sklearn.metrics import accuracy_score
df=pd.read_csv(r"C:\\smec\\workspace\\pymysqlworks\\User_Data.csv")
print(df)
X=df.iloc[:,[2,3]].values
y=df.iloc[:,4].values
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=0)
from sklearn.preprocessing import StandardScaler
st_x=StandardScaler()
x_train=st_x.fit_transform(x_train)
x_test=st_x.transform(x_test)
from sklearn.naive_bayes import GaussianNB
classifier=GaussianNB()
classifier.fit(x_train,y_train)
y_pred=classifier.predict(x_test)
accuracy=accuracy_score(y_test,y_pred)
print('Accuracy:%.2f' % (accuracy*100))


import numpy as nm
import matplotlib.pyplot as mtp
import pandas as pd
from sklearn.metrics import accuracy_score
df=pd.read_csv(r"C:\\smec\\workspace\\pymysqlworks\\User_Data.csv")
print(df)
X=df.iloc[:,[2,3]].values
y=df.iloc[:,4].values
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=0)
from sklearn.tree import DecisionTreeClassifier
classifier=DecisionTreeClassifier(criterion='entropy',random_state=0)
classifier.fit(x_train,y_train)
y_pred=classifier.predict(x_test)
from sklearn.metrics import accuracy_score
accuracy=accuracy_score(y_test,y_pred)
print('Accuracy:%.2f' % (accuracy*100))



import numpy as nm
import matplotlib.pyplot as mtp
import pandas as pd
from sklearn.metrics import accuracy_score
df=pd.read_csv(r"C:\\smec\\workspace\\pymysqlworks\\User_Data.csv")
print(df)
X=df.iloc[:,[2,3]].values
y=df.iloc[:,4].values
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=0)
from sklearn.preprocessing import StandardScaler
st_x=StandardScaler()
x_train=st_x.fit_transform(x_train)
x_test=st_x.transform(x_test)
from sklearn.ensemble import RandomForestClassifier
classifier=RandomForestClassifier(n_estimators=10,criterion="entropy")
classifier.fit(x_train,y_train)
y_pred=classifier.predict(x_test)
from sklearn.metrics import accuracy_score
accuracy=accuracy_score(y_test,y_pred)
print('Accuracy:%.2f' % (accuracy*100))



import numpy as nm
import matplotlib.pyplot as mtp
import pandas as pd
from sklearn.metrics import accuracy_score
df=pd.read_csv(r"C:\\smec\\workspace\\pymysqlworks\\User_Data.csv")
print(df)
X=df.iloc[:,[2,3]].values
y=df.iloc[:,4]
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=0)
from sklearn.preprocessing import StandardScaler
st_x=StandardScaler()
x_train=st_x.fit_transform(x_train)
x_test=st_x.transform(x_test)
from xgboost import XGBClassifier
classifier=XGBClassifier()
classifier.fit(x_train,y_train)
y_pred=classifier.predict(x_test)
from sklearn.metrics import accuracy_score
accuracy=accuracy_score(y_test,y_pred)
print('Accuracy:%.2f' %(accuracy*100))



import numpy as nm
import pandas as pd
df=pd.read_csv()
x=df.iloc[:,:-1].values
y=df.iloc[:,4].values
from sklearn.preprocessing import LabelEncoder,OneHotEncoder
from sklearn.compose import ColumnTransformer
LabelEncoder_x=LabelEncoder()
x[:,3]=LabelEncoder_x.fit_transform(x[:,3])
ct=ColumnTransformer([("State",OneHotEncoder(),[3])],remainder='passthrough')
x=ct.fit_transform(x)
x=x[:,1:]
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=0)
from sklearn.linear_model import LinearRegression
regressor=LinearRegression()
regressor.fit(x_train,y_train)
y_pred=regressor.predict(x_test)
print('train score:',regressor.score(x_train,y_train))
print('train score:',regressor.score(x_test,y_test))"""
 