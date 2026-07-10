# ndarray --> n-dimensional array

import numpy as np
x = np.array([[-2,-1,0,5],[9,4,5,-7],[9,7,6,5]],np.int16) # unsigned int

print(x)

print(x.shape) # şeklini söyle kaç sütun satır
print(x.ndim) # boyut sayısını söyle
print(x.dtype)# veri tipini verir
print(x.size)#eleman sayısını verir
print(x.T)# transpozesini alır satırları sütün sütünları satır yapar.
