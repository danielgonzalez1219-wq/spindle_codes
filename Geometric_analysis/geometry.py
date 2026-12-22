import numpy as np
import tifffile as tf
from skimage.measure import label,regionprops
from sklearn.decomposition import PCA
import sys
#parameters
name_tif = sys.argv[1]
name_file = sys.argv[2]
xy_size,z_size = sys.argv[3],sys.argv[4]
stk = tf.imread(name_tif)
#functions
center = lambda data,n,sizes:data[n].centroid*sizes# define the center of mass

def project_size(coords,axe):# project coordinates ontoa defined axis
    axe = axe/np.linalg.norm(axe)
    proj = []
    for coord in coords: proj.append(np.dot(coord,axe))
    return np.max(proj) - np.min(proj)

def long_axis(data,n,sizes):# define the 2 main axes using a 2 PCA, with their respecting size
    coor = data[n].coords*sizes - center(data,n,sizes)
    pca = PCA(2)
    pca.fit(coor)
    vec1,vec2 = np.array(pca.components_)
    size1,size2 = project_size(data[n].coords,vec1),project_size(data[n].coords,vec2)
    return vec1,vec2,size1,size2

def take_data(stk,sizes):# apply the previous functions to define the main axes for each labels at every frames
    num = np.max(stk)
    data = regionprops(label(stk))
    labs = []
    cen,vec1,vec2,size1,size2 = [],[],[],[],[]
    for n in range(num):
        cen.append(center(data,n,sizes))
        dat = long_axis(data,n,sizes)
        vec1.append(dat[0])
        vec2.append(dat[1])
        size1.append(dat[2])
        size2.append(dat[3])
        labs.append(n+1)
    return labs,cen,vec1,size1,vec2,size2
######################################################################################################
sizes = np.array([float(z_size),float(xy_size),float(xy_size)])
print(take_data(stk,sizes))
