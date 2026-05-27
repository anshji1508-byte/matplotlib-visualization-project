import matplotlib.pyplot as plt
import numpy as np

#Given

x=np.linspace(-5,5,100)
y=np.linspace(-5,5,100)

X,Y=np.meshgrid(x,y)

# Non-Linear surface (advanced)

Z=np.sin(np.sqrt(X**2+Y**2))+0.1*(X**2+Y**2) 

# Assuming Z is a loss function depends on two parameters x and y


# Plotting the surface

fig=plt.figure(1,figsize=(10,6))

ax=fig.add_subplot(111,projection='3d')

Surface=ax.plot_surface(X,Y,Z,cmap='autumn')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3d Surface Plot',color='red',fontdict={'fontsize':15,'fontweight':'bold'})
ax.text(x=0,y=0,z=np.min(Z),s=f'Minimum Point')
fig.colorbar(mappable=Surface,ax=ax)
plt.show()