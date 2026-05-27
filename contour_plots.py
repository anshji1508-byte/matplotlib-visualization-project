import matplotlib.pyplot as plt
import numpy as np

#Given

x=np.linspace(-5,5,100)
y=np.linspace(-5,5,100)

X,Y=np.meshgrid(x,y)

# Non-Linear surface (advanced)

Z=np.sin(np.sqrt(X**2+Y**2))+0.1*(X**2+Y**2) 

# Assuming Z is a loss function depends on two parameters x and y

fig=plt.figure(1,figsize=(10,6))

ax=fig.add_subplot(111)

Surface=ax.contourf(X,Y,Z,cmap='autumn')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_title('Contour Plots',color='red',fontdict={'fontsize':15,'fontweight':'bold'})
fig.colorbar(mappable=Surface,ax=ax)
plt.show()