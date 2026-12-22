import tifffile as tf
import numpy as np
from skimage.measure import label,regionprops
from sklearn.decomposition import PCA
import sys
###parametrers
name = sys.argv[1]
outname = sys.argv[2]

### optional parameters
print("Starting...")
seg = tf.imread(name)
print("shape is :",seg.shape)
# select the label ("all" for all labels)
if len(sys.argv)>=4:
    if sys.argv[3]=="all":a,b = 0,len(seg)
    else: a,b = sys.argv[3].rstrip().split(":") 
else:a,b = 0,len(seg)
seg = seg[int(a):int(b)]
# define the image proportion, if not, dx, dy and dz are considered the same
if len(sys.argv)>=5:v1,v2,v3 = sys.argv[4].rstrip().split(":") 
else:v1,v2,v3 = 1,1,1
scale = np.array([float(v1),float(v2),float(v3)])

#define the main axis using a 1D PCA
data = [[[np.array(v)*scale for v in l.coords] for l in regionprops(label(f)) if l.area>5000] for f in seg]
print(f"shapes extracted")
longaxis = [[[np.mean(np.array(o),axis = 0),PCA(1).fit(np.array(o)).components_]for o in d]for d in data]
print(f"parameters extracted")
# write the data in a CSV file
with open(outname,"w") as file:
    file.write("time\tobj_id\tcenx\tceny\tcenz\tcenx\tceny\tcenz\n")
    for t,time in enumerate(longaxis):
        print(f"doing time {t+a}")
        for n,obj in enumerate(time):
            cen,vec = obj
            vec = vec[0]
            cz,cy,cx = cen
            vz,vy,vx = vec
            file.write(f"{t+a}\t{n}\t{cx}\t{cy}\t{cz}\t{vx}\t{vy}\t{vz}\n")
