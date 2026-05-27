import matplotlib.pyplot as plt
import numpy as np

#Given

X=np.random.rand(50)
Y=np.random.rand(50)
Z=np.random.rand(50)




fig=plt.figure(1,figsize=(10,6))

ax=fig.add_subplot(111,projection='3d')

Surface=ax.plot(X,Y,Z,c='r',linestyle='--',linewidth=1,marker='D') #type: ignore
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3d Line Plot',color='red',fontdict={'fontsize':15,'fontweight':'bold'})
plt.show()