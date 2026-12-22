import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation,FFMpegFileWriter

#get_ipython().run_line_magic('matplotlib', 'inline')
##############################################################################################################
def timeline(t):# position are data stored in a CSV file ordered by timepoints. this function separate each element, and go through the obect "position" timewise.
    global ax,position
    t = t%14
    x1 = position['A1X']
    y1 = position['A1Y']
    z1 = position['A1Z']
    x2 = position['A2X']
    y2 = position['A2Y']
    z2 = position['A2Z']
    x3 = position['AX']
    y3 = position['AY']
    z3 = position['AZ']
    c = position['Time (min)']

    ax.clear()
    # create the image using matplotlib.pyplot
    if t !=0: 
        ax.scatter(x1[:t], y1[:t], z1[:t], c=c[:t], cmap=plt.plasma(),vmin = 0,vmax=13,s = 150, alpha = 1)
        ax.scatter(x2[:t], y2[:t], z2[:t], c=c[:t], cmap=plt.summer(),vmin = 0,vmax=13, s = 150, alpha = 1)
        ax.plot([x1[t-1],x2[t-1]], [y1[t-1],y2[t-1]], [z1[t-1],z2[t-1]],color = "gray",linewidth = 3)
    else:
        ax.scatter(x3, y3, z3, s = 600, marker = '*', color='black',vmin = 0,vmax=13, alpha = 1)
    ax.scatter(x3, y3, z3, s = 600, marker = '*', color='black',vmin = 0,vmax=13, alpha = 1)

    ax.set_xlabel('Left-Right axis', fontsize=20, labelpad = 25)
    ax.set_ylabel('Anterior-Posterior axis', fontsize=20, labelpad = 25)
    ax.set_zlabel('Animal-Vegetal axis', fontsize=20, labelpad = 25)

    ax.plot(x1[:t], y1[:t], z1[:t], color="purple", alpha= 0.3)
    ax.plot(x2[:t], y2[:t], z2[:t], color="green", alpha= 0.3)

    ax.xaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax.yaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax.zaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax.set_xlim((160,210))
    ax.set_ylim((120,180))
    ax.set_zlim((40,60))
    ax.view_init(elev=-155, azim=53, roll=0)
    #fig.savefig(f"name_{t}.pdf")

    return ax
##############################################################################################################
position = pd.read_csv('20240214-Project003_Quantifications.csv')
# same as the timeline function, but plotting every timpoint at once
fig = plt.figure(figsize=(20,20))
ax = fig.add_subplot(projection='3d')

#anim = FuncAnimation(fig,timeline)
#writervideo = FFMpegFileWriter(fps = 3)
#anim.save("name.gif")


x1 = position['A1X']
y1 = position['A1Y']
z1 = position['A1Z']
x2 = position['A2X']
y2 = position['A2Y']
z2 = position['A2Z']
x3 = position['AX']
y3 = position['AY']
z3 = position['AZ']
c = position['Time (min)']

img1 = ax.scatter(x1, y1, z1, c=c, cmap=plt.plasma(), s = 150, alpha = 1)
img2 = ax.scatter(x2, y2, z2, c=c, cmap=plt.summer(), s = 150, alpha = 1)
img3 = ax.scatter(x3, y3, z3, s = 600, marker = '*', color='black', alpha = 1)
line1 = ax.plot(x1, y1, z1, color="purple", alpha= 0.3)
line2 = ax.plot(x2, y2, z2, color="green", alpha= 0.3)
ax.set_xlabel('Left-Right axis', fontsize=20, labelpad = 25)
ax.set_ylabel('Anterior-Posterior axis', fontsize=20, labelpad = 25)
ax.set_zlabel('Animal-Vegetal axis', fontsize=20, labelpad = 25)
ax.xaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
ax.yaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
ax.zaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
xlabels = ['','Left', '','','','Right']
ax.set_xticklabels(xlabels)
ylabels = ['','Anterior', '','','','','Posterior']
ax.set_yticklabels(ylabels)
zlabels = ['','Vegetal', '','','','','','','','Animal']
ax.set_zticklabels(zlabels)
ax.tick_params(labelsize=15, pad = 20,)
#cbar1 = plt.colorbar(img1, ax=ax, location='bottom', shrink=0.6)
#bar1.ax.tick_params(labelsize=15)
#cbar1.set_label('Time (min)',fontsize=20, labelpad = 10)
#cbar1.ax.set_title('Anterior',fontsize = 20)
#cbar2 = plt.colorbar(img2, ax=ax, location='bottom', shrink=0.6, pad = 20)
#cbar2.ax.tick_params(labelsize=15)
#cbar2.ax.set_title('Posterior',fontsize = 20)
#anim = FuncAnimation(fig,timeline)
plt.show()
#plt.savefig('3dplot_20240214-Project003.pdf')
