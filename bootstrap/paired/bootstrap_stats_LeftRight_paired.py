import numpy as np
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt
import scipy.stats as stat
import matplotlib.animation as anim
################################################################
def read_csv(file,corr = False):# Read a CSV file and convert it into a list of 3D coordinates
    liste = []
    sublist = []
    with open(file,"r") as f:
        for line in f:
            n = line.rstrip().split("\t")
            if len(n)>=4:
                if corr:
                    t,_,y,x,z,vy,vx,vz = n
                    sublist.append(np.array([t,x,y,z,vx,vy,vz]))
                else:
                    _,x,y,z = n
                    sublist.append(np.array([x,y,z]))
            else:
                liste.append(sublist.copy())
                sublist = []
    liste.append(sublist.copy())
    if corr: liste = list(sort_dataset(liste))
    else: 
        liste = np.array([interp(np.array(lis).T) for lis in liste])
    return liste

def interp(data,l = 100):# linear interpolation
    newdata = []
    for d in data:
        length = len(d)
        new = interp1d(np.linspace(0,1,length),np.array(d).T)(np.linspace(0,1,l))
        newdata.append(new)
    return np.array(newdata)

def sort_data(data):# sort data into left and right coordinates
    data2 = np.array([[data[2*n],data[2*n+1]] for n in range(int(len(data)/2))])
    data_l,data_r = interp(data2[:,0,-3:].T),interp(data2[:,1,-3:].T)
    return data_l,data_r

def sort_dataset(dataset): # Apply sort_data to all dataset
    dataset_left,dataset_right = [],[]
    for data in dataset:
        data_left,data_right = sort_data(np.array(data))
        dataset_left.append(data_left)
        dataset_right.append(data_right)
    print(np.array(dataset_left).shape)
    return np.array([dataset_left,dataset_right])

normit = lambda vec: vec/np.linalg.norm(vec)# Normalize a vector

def stats(sample):# compute the mean and the standard error from the mean
    m,s,n = np.mean(sample),np.std(sample),len(sample)
    #t = stat.t.ppf(0.975,df = n-1)
    e = s/np.sqrt(n)
    return [m,m-s,m+s]

def bootstrap(er2,mb2,spin2,iter = 2500):# compute a bootstrapping method on the angle between the left and right element (ER, Membrane or Spindle)
    final_em,final_es,final_ms = [],[],[]
    final_em2,final_es2,final_ms2 = [],[],[]
    for num,er1,mb1,spin1 in zip([0,1],er2,mb2,spin2):
        er,mb,spin = np.array(er1).T,np.array(mb1).T,np.array(spin1).T
        for e,m,s in zip(er,mb,spin):
            sample_em,sample_es,sample_ms = [],[],[]
            for _ in range(iter):
                ve,vm,vs = e[:,np.random.randint(e.shape[1])],m[:,np.random.randint(m.shape[1])],s[:,np.random.randint(s.shape[1])]
                em,es,ms = np.arccos(np.abs(np.dot(normit(ve),normit(vm)))),np.arccos(np.abs(np.dot(normit(ve),normit(vs)))),np.arccos(np.abs(np.dot(normit(vm),normit(vs))))
                sample_em.append(em*180/np.pi)
                sample_es.append(es*180/np.pi)
                sample_ms.append(ms*180/np.pi)
            if num == 0:
                final_em.append(stats(sample_em))
                final_es.append(stats(sample_es))
                final_ms.append(stats(sample_ms))
            if num == 1:
                final_em2.append(stats(sample_em))
                final_es2.append(stats(sample_es))
                final_ms2.append(stats(sample_ms))
    return np.array(final_em),np.array(final_es),np.array(final_ms)#+np.array(final_em2))/2+np.array(final_es2))/2+np.array(final_ms2))/2

def animate(t):# create an animation of each element (ER, Membrane or Spindle) as arrows to visualize the angle between them over time
    global ax,m_Er_l,m_Er_r,m_Mb_l,m_Mb_r,m_Spin_l,m_Spin_r
    ax.clear()
    v_Er_l,v_Er_r,v_Mb_l,v_Mb_r,v_Spin_l,v_Spin_r = m_Er_l[:,t],m_Er_r[:,t],m_Mb_l[:,t],m_Mb_r[:,t],normit(m_Spin_l[:,t]),normit(m_Spin_r[:,t])
    left,right = np.array([1,0,0]),np.array([-1,0,0])
    plan,plan_tri = np.array([[0,1,1],[0,-1,1],[0,-1,-1],[0,1,-1]]).T,np.array([[0,1,2],[0,2,3]])
    #ax.plot_trisurf(plan[0],plan[1],plan[2],triangles = plan_tri,alpha = 0.2)
    ax.scatter(left[0],left[1],left[2],color = "k")
    #ax.scatter(right[0],right[1],right[2],color = "b")
    #ax.quiver([0],[0],[0],[0],[1],[0],color = "red")
    #ax.quiver([0,0],[0,0],[0,0],[0,0],[0,0],[1,-1],color = "green")

    ax.quiver([left[0],left[0]],[left[1],left[1]],[left[2],left[2]],
              [v_Er_l[0],-v_Er_l[0]],[v_Er_l[1],-v_Er_l[1]],[v_Er_l[2],-v_Er_l[2]],
              color = "gray",linewidths = 5)
    
    ax.quiver([left[0],left[0]],[left[1],left[1]],[left[2],left[2]],
              [2*v_Mb_l[0],-2*v_Mb_l[0]],[2*v_Mb_l[1],-2*v_Mb_l[1]],[2*v_Mb_l[2],-2*v_Mb_l[2]],
              color = "magenta",linewidths = 5)

    ax.quiver([left[0],left[0]],[left[1],left[1]],[left[2],left[2]],
              [v_Spin_l[0],-v_Spin_l[0]],[v_Spin_l[1],-v_Spin_l[1]],[v_Spin_l[2],-v_Spin_l[2]],
              color = "green",linewidths = 5)
    ax.set_title(f"time:{t/4}")
    ax.set_xlim((0,2))
    ax.set_ylim((-1,1))
    ax.set_zlim((-1,1))
    ax.view_init(elev=-148, azim=50, roll=0)

    ax.set_xlabel('Left <---> midline', fontsize=20)
    ax.set_ylabel('Posterior <---> Anterior', fontsize=20)
    ax.set_zlabel('Vegetal <---> Animal', fontsize=20)
    ax.xaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax.yaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax.zaxis.set_pane_color((1.0, 1.0, 1.0, 0.0))
    ax.set_xticklabels([])
    ax.set_yticklabels([]) 
    ax.set_zticklabels([]) 
    return ax

#############################################################################################################################################
fig = plt.figure()
ax = fig.add_subplot(projection="3d")

Er=read_csv("ER.txt",True)
Mb=read_csv("Mb.txt",True)
Spin_l=read_csv("Spindle_left.txt")
Spin_r =read_csv("Spindle_right.txt")
Spin = [Spin_l,Spin_r]

#EM_bs,ES_bs,MS_bs = bootstrap(Er,Mb,Spin)

m_Er_l,m_Er_r = np.mean(Er,axis = 1)
m_Mb_l,m_Mb_r = np.mean(Mb,axis = 1)
m_Spin_l,m_Spin_r = np.mean(Spin_l,axis = 0),np.mean(Spin_r,axis = 0)
print(np.array(m_Er_l).shape,np.array(m_Mb_l).shape,np.array(m_Spin_l).shape)

# Animation
#animation = anim.FuncAnimation(fig,animate,100)
animate(0)
plt.show()
#plt.plot(EM_bs[:,0],color = "r")
#plt.plot(ES_bs[:,0],color = "g")
#plt.plot(MS_bs[:,0],color = "b")

#plt.fill_between(np.linspace(0,99,len(EM_bs)),EM_bs[:,1],EM_bs[:,2],color = "r", alpha = 0.3)
#plt.fill_between(np.linspace(0,99,len(ES_bs)),ES_bs[:,1],ES_bs[:,2],color = "g", alpha = 0.3)
#plt.fill_between(np.linspace(0,99,len(MS_bs)),MS_bs[:,1],MS_bs[:,2],color = "b", alpha = 0.3)
#plt.show()

#with open("data.txt","w") as f:
    #for a,b,c in zip(EM_bs,ES_bs,MS_bs):
        #f.write(f"{a[0]};{a[2]-a[0]};{b[0]};{b[2]-b[0]};{c[0]};{c[2]-c[0]}\n")

