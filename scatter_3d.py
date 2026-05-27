import matplotlib.pyplot as plt
import numpy as np

#Given

X=np.random.rand(50)
Y=np.random.rand(50)
Z=np.random.rand(50)




fig=plt.figure(1,figsize=(10,6))

ax=fig.add_subplot(111,projection='3d')

Surface=ax.scatter(X,Y,Z,cmap='autumn') #type: ignore
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3d Scatter Plot',color='red',fontdict={'fontsize':15,'fontweight':'bold'})
fig.colorbar(mappable=Surface,ax=ax)
plt.show()