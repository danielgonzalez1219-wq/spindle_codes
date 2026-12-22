import numpy as np
import tifffile as tf
from skimage.measure import label,regionprops
from sklearn.decomposition import PCA
import sys
######################################################################################################
name_tif = sys.argv[1]
name_file = sys.argv[2]
xy_size,z_size = sys.argv[3],sys.argv[4]
stk = tf.imread(name_tif)
######################################################################################################
center = lambda data,n,sizes:data[n].centroid*sizes

def project_size(coords,axe): # project every coordinates of a 3D obect onto an axis
    axe = axe/np.linalg.norm(axe)
    proj = []
    for coord in coords: proj.append(np.dot(coord,axe))
    return np.max(proj) - np.min(proj)

def long_axis(data,n,sizes): # define the main axes of a 3D object using PCA
    print(data,n,sizes)
    coor = data[n].coords*sizes - center(data,n,sizes)
    pca = PCA(3)
    pca.fit(coor)
    vec1,vec2,vec3 = np.array(pca.components_)
    size1,size2,size3 = project_size(data[n].coords*sizes,vec1),project_size(data[n].coords*sizes,vec2),project_size(data[n].coords*sizes,vec3)
    return vec1,vec2,vec3,size1,size2,size3

def take_data(stk,sizes): # tae a segmented image and compute the main axes and their respective size for every label
    num = np.max(stk)+1
    data = regionprops(label(stk))
    labs = []
    cen,vec1,vec2,vec3,size1,size2,size3 = [],[],[],[],[],[],[]
    index = 0
    for n in range(1,num):
        print(n)
        if np.sum(stk == n)>1000:
            print(index, np.sum(stk == n))
            cen.append(center(data,index,sizes))
            dat = long_axis(data,index,sizes)
            vec1.append(dat[0])
            vec2.append(dat[1])
            vec3.append(dat[2])
            size1.append(dat[3])
            size2.append(dat[4])
            size3.append(dat[5])
            labs.append(n)
            index +=1
    return labs,cen,vec1,size1,vec2,size2,vec3,size3
######################################################################################################
sizes = np.array([float(z_size),float(xy_size),float(xy_size)])
alldata = np.zeros((3,7,20,3))
for t,s in enumerate(stk): # unify every data in one big matrix
    print("time: ",t)
    if t==2:s = s-(s==2)*1
    s = s*(s<4)
    labs,cen,vec1,size1,vec2,size2,vec3,size3 = take_data(s,sizes)
    for n,l in enumerate(labs):
        alldata[l-1,0,t] = cen[n]
        alldata[l-1,1,t] = vec1[n]
        alldata[l-1,2,t,0] = size1[n]
        alldata[l-1,3,t] = vec2[n]
        alldata[l-1,4,t,0] = size2[n]
        alldata[l-1,5,t] = vec3[n]
        alldata[l-1,6,t,0] = size3[n]
with open(name_file,"w") as f: # write a CSV file with all axes, their size and the centers of mass
    f.write("Time;CenX;CenY;CenZ;Vec1X;Vec1Y;Vec1Z;Size1;Vec2X;Vec2Y;Vec2Z;Size2:Vec3Y;Vec3Z;Size3\n")
    for l,lab in enumerate(alldata):
        f.write("Label" + str(l+1)+"\n")
        for t in range(20):
            print(l," : time ",t)
            if np.sum(lab[0,t])>0:f.write(str(t+1)+ ";" + str(lab[0,t,0])+";" + str(lab[0,t,1])+";" + str(lab[0,t,2])+";" + str(lab[1,t,0])+";" + str(lab[1,t,1])+";" + str(lab[1,t,2])+";" + str(lab[2,t,0])+";" + str(lab[3,t,0])+";" + str(lab[3,t,1])+";" + str(lab[3,t,2])+";" + str(lab[4,t,0])+";" + str(lab[5,t,0])+";" + str(lab[5,t,1])+";" + str(lab[5,t,2])+";" + str(lab[6,t,0])+"\n")
        f.write("\n")

