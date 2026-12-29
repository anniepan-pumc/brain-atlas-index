"""Make small, colored RAS montage previews from atlas labels. No MRI intensity images are used."""
import numpy as np, nibabel as nib, colorsys,base64,zlib,struct
from scipy.ndimage import affine_transform
def palette(k):
 # Deterministic colors in label order. No thematic meaning.
 return tuple(round(255*c) for c in colorsys.hls_to_rgb((0.485+k*.38196601125)%1,[.60,.67,.57,.69,.56][k%5],[.82,.88,.79][k%3]))
def png(a,cols):
 def block(name,b):
  return struct.pack('>I',len(b))+name+b+struct.pack('>I',zlib.crc32(name+b))
 h,w=a.shape
 # Store just a flattened color plate. The source volume is never embedded.
 indexed=len(cols)<=256
 rows=a.astype('uint8') if indexed else np.array(cols,dtype='uint8')[a].reshape(h,-1)
 scan=b''.join(b'\0'+r.tobytes() for r in rows)
 return base64.b64encode(b'\x89PNG\r\n\x1a\n'+block(b'IHDR',struct.pack('>IIBBBBB',w,h,8,3 if indexed else 2,0,0,0))+(block(b'PLTE',np.asarray(cols,'uint8').tobytes())if indexed else b'')+block(b'IDAT',zlib.compress(scan,9))+block(b'IEND',b'')).decode()
def canonical(a,aff):
 assert a.ndim==3 and np.isfinite(aff).all() and abs(np.linalg.det(aff[:3,:3]))>1e-9
 if np.max(nib.affines.obliquity(aff))>np.deg2rad(.4):
  from nibabel.spaces import vox2out_vox
  step=np.min(nib.affines.voxel_sizes(aff))
  shape,axis=vox2out_vox((a.shape,aff),voxel_sizes=(step,)*3)
  a=affine_transform(a,np.linalg.inv(aff)@axis,output_shape=shape,order=0,prefilter=False)
  aff=axis
 else:
  o=nib.orientations.io_orientation(aff)
  a=nib.orientations.apply_orientation(a,o)
  return a, nib.affines.voxel_sizes(aff)[np.argsort(o[:,0])]
 return a,nib.affines.voxel_sizes(aff)
def frames(a,spacing,axis):
 # Use occupied slices only. Balance coverage and number of regions in the default view.
 proj=np.count_nonzero(a,axis=tuple(k for k in range(3)if k!=axis))
 avail=np.where(proj>=max(1,proj.max()*.13))[0]
 def section(j):
  return np.moveaxis(a,axis,0)[j].T[::-1,:] if axis else np.moveaxis(a,axis,0)[j].T[::-1,::-1]
 def score(j):
  vals=np.unique(section(j))
  return (proj[j]/proj.max())**.62*(max(1,len(vals)-1)**.52)
 choices=[max(g,key=score)for g in np.array_split(avail,min(5,len(avail)))]
 default=int(np.argmax([score(i) for i in choices]))
 sz=[float(spacing[i]) for i in range(3)if i!=axis]
 h,w=section(choices[0]).shape
 W,H=w*sz[0],h*sz[1]
 scale=min(208/max(W,H),1/min(sz))
 tw,th=max(1,round(W*scale)),max(1,round(H*scale))
 yi=((np.arange(th)+.5)*h/th).astype(int)
 xi=((np.arange(tw)+.5)*w/tw).astype(int)
 out=[section(j)[np.ix_(yi,xi)] for j in choices]
 assert min(np.count_nonzero(img) for img in out)>0
 return out,choices,default
def montage(a,aff,labels,gradient=False):
 a,sp=canonical(a,aff)
 assert np.all(np.isfinite(a))
 nz=a!=0
 box=[]
 for dim in range(3):
  s=np.flatnonzero(nz.any(axis=tuple(i for i in range(3) if i!=dim)))
  box.append(slice(s[0],s[-1]+1))
 del nz
 a=a[tuple(box)]
 views=[frames(a,sp,axis) for axis in (2,1,0)]
 ids=sorted(set(int(v)for frameset,_,_ in views for img in frameset for v in np.unique(img) if v))
 assert ids
 cols=[(12,27,43)]+[palette(i) for i in range(len(ids))]
 if gradient:
  shades=['354980','3162a1','237da4','22a1af','33bd9f','68d687','c3e276','ffdf63','fca255','fb6559']
  cols=[cols[0]]+[tuple(bytes.fromhex(shades[k-1]))for k in ids]
 assert len(set(cols))==len(cols)
 key=[['%02x%02x%02x'%col,n,str(labels.get(n,'')).strip()]for col,n in zip(cols[1:],ids)]
 planes=[]
 for axis,(arr,cuts,best) in zip((2,1,0),views):
  image=np.searchsorted([0]+ids,np.concatenate(arr,axis=1))
  planes.append(dict(w=arr[0].shape[1],h=arr[0].shape[0],cuts=[int(box[axis].start+j+1)for j in cuts],at=best,img=png(image,cols)))
 return dict(planes=planes,key=key)


if __name__ == '__main__':
 import sys
 from pathlib import Path
 if len(sys.argv)!=3:
  raise SystemExit('Usage: python render.py LABELS.nii.gz OUTPUT_DIRECTORY')
 volume=nib.load(sys.argv[1])
 data=np.asanyarray(volume.dataobj).squeeze()
 if data.ndim!=3 or not np.isfinite(data).all() or data.min()<0 or not np.allclose(data,np.rint(data),rtol=0,atol=1e-5):
  raise SystemExit('Requires a 3D volume of nonnegative integer labels.')
 result=montage(np.rint(data).astype('int32'),volume.affine,{})
 out=Path(sys.argv[2])
 out.mkdir(exist_ok=True,parents=True)
 for name,plane in zip(['axial','coronal','sagittal'], result['planes']):
  (out/(name+'.png')).write_bytes(base64.b64decode(plane['img']))
  print(name,plane['cuts'],'initial',plane['cuts'][plane['at']])
