#import matplotlib
#print(matplotlib.__version__)

'''import matplotlib.pyplot as plt
import numpy as np
xpoints=np.array([0,6])
ypoints=np.array([0,250])
plt.plot(xpoints,ypoints)
plt.show()


import matplotlib.pyplot as plt
import numpy as np
xpoints=np.array([1,2,6,8])
ypoints=np.array([3,8,1,10])
plt.plot(xpoints,ypoints)
plt.show()


import matplotlib.pyplot as plt
import numpy as np
ypoints=np.array([3,8,1,10])
plt.plot(ypoints,marker='o')
plt.show()


import matplotlib.pyplot as plt
import numpy as np
ypoints=np.array([3,8,1,10])
plt.plot(ypoints,marker='*')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
ypoints=np.array([3,8,1,10])
plt.plot(ypoints,linestyle='dashed line')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
ypoints=np.array([3,8,1,10])
plt.plot(ypoints,color='r')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xpoints=np.array([0,6])
ypoints=np.array([0,250])
plt.plot(xpoints,ypoints,'og')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array([80,85,90,95,100,105,110])
y=np.array([240,250,260,270,280,290,300])
plt.plot(x,y)
plt.xlabel("average pulse")
plt.ylabel("calorie burnage")
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array([80,85,90,95,100,105,110])
y=np.array([240,250,260,270,280,290,300])
plt.plot(x,y)
plt.title("sports watch data")
plt.xlabel("average pulse")
plt.ylabel("calorie burnage")
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array([80,85,90,95,100,105,110])
y=np.array([240,250,260,270,280,290,300])
plt.plot(x,y)
plt.title("sports watch data")
plt.xlabel("average pulse")
plt.ylabel("calorie burnage")
plt.grid()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array([0,1,3,6])
y=np.array([3,8,1,10])
plt.subplot(1,2,1)
plt.plot(x,y)
x=np.array([0,1,3,6])
y=np.array([10,20,30,40])
plt.subplot(1,2,2)
plt.plot(x,y)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array([5,7,8,7,2,17,3,9,55])
y=np.array([99,68,55,46,88,99,13,56,77])
plt.scatter(x,y)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array([5,7,8,7,2,17,3,9,55])
y=np.array([99,68,55,46,88,99,13,56,77])
plt.scatter(x,y,color='hotpink')
x=np.array([5,7,97,78,17,2,4,65])
y=np.array([99,6,55,4,8,99,13,5])
plt.scatter(x,y,color='#88c999')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.array(["a","b","c","d"])
y=np.array([3,8,1,10])
plt.bar(x,y,color="red",width=0.1)
plt.show()

import matplotlib.pyplot as plt
categories=['apple','banana','cherries','dates']
values=[25,40,30,10]
colors=['red','yellow','pink','brown']
plt.bar(categories,values,color=colors)
plt.xlabel('fruit type')
plt.ylabel('quantity sold')
plt.title('fruit sales chart')
plt.show()'''

import matplotlib.pyplot as plt
years=[2017,2018,2019,2020,2022]
mpg=[17.7,21.2,18.7,17.1,21.6]
plt.bar(years,mpg)
for i in range(len(mpg)):
    plt.text(years[i],mpg[i]+0.5,str(mpg[i]),ha='center',fontsize=10,fontweight='bold')
plt.xlabel('years of car release',fontsize=12)
plt.ylabel('averagemiles per gallon(mpg)',fontsize=12)
plt.title('average mpg in cars[2017-2023]',fontsize=14)
plt.xticks(years,rotation=45)
plt.show()
