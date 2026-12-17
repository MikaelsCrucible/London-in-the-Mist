"""Peak-based coarse canopy infill at the edge of the managed city, height AGL from EA LiDAR."""
import pickle,numpy as np
from scipy.ndimage import maximum_filter, gaussian_filter
from rasterio.features import rasterize
from rasterio.transform import from_origin
data=pickle.load(open('build/city.bin','rb'))
z=np.load('build/survey.npz')
chm=z['surface']-z['terrain']
chm[(chm<3)|(chm>35)]=0
chm=gaussian_filter(chm,.94)
pts=(chm==maximum_filter(chm,9))&(chm>6.2)
gset=[g for _,_,g,_ in data['buildings']]+[data['river']]+[g for _,_,g in data['bridges']]
mask=rasterize(((g,1) for g in gset),out_shape=chm.shape,transform=from_origin(-2000,1600,1,1),all_touched=True,dtype='uint8')
mask=maximum_filter(mask,9)
pts[mask>0]=False;pts[1010:2622,1083:2748]=False
y,x=np.where(pts)
a=np.column_stack((x-1999.5,1599.5-y,chm[y,x])).astype('f')
np.save('build/canopy.npy',a)
print(len(a),np.percentile(a[:,2],[5,25,50,75,95]))
