#import seaborn as sns
#print(sns.get_dataset_names())

import seaborn as sns
'''print(sns.get_dataset_names())
df=sns.load_dataset('iris')
print(df.head())


from matplotlib import pyplot as plt 
df=sns.load_dataset('car_crashes')
plt.scatter(df.speeding,df.alcohol)
plt.show()'''


from matplotlib import pyplot as plt 
df=sns.load_dataset('iris')
sns.lineplot(x="sepal_length",y="sepal_width",data=df)
sns.set_style("darkgrid")
plt.title('title using matplotlib')
plt.show()

