import matplotlib.pyplot as plt
import numpy as np

fig,a =  plt.subplots(3)
plt.subplots_adjust(bottom=2,top=4,left=2,right=4)

x = np.arange(1,10)
a[0].plot(x,x)
a[0].set_title('y=x')
a[1].plot(x,x*x)
a[1].set_title('y=x^2')
a[2].plot(x,x*x*x)
a[2].set_title('y=x^3')
plt.show()
