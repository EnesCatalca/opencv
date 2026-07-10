import numpy as np
x = np.array([1,2,3],np.int16) # buradaki 16 bellekte kapladığı yeri gösteriyor.  Tek boyutlu bir dizi oluştu.
print(x)
print(type(x))
print(x[0]);print(x[1]),print(x[1])#elemanlara erişim

print(x[-1])
print(x[-2])
print(x[-3])

#İki boyutlu dizi 
y = np.array([[1,2,3],[4,5,6]],np.int16)#2 boyutlu dizi oluşturma
print(y)

print("-----")
print(y[0]);print(y[0,0]);print(y[0,1]);print(y[0,2])#0. dizi ve elemanlarını teker teker yazdırma
print("-----")
print(y[1]);print(y[1,0]);print(y[1,1]);print(y[1,2])#1. dizi ve elemanlarını teker teker yazdırma

print(y[:,0]);print(y[:,1]);print(y[:,2])#sütünlara erişmenin yolu : ,0 şeklinde olursa 0. sütundaki değerleri yazdırır.
print("-----")
print(y[0,:]);print(y[1,:]) # satırlara erişmenin yolu 0, : şeklinde olursa 0. satırdaki tüm elemanları yazdırır.

#3 boyutlu dizi 
import numpy as np

z = np.array([ [[1,2,3],[4,5,6]], [[7,8,9],[10,11,12]] ],np.int16)# 3. diziyi tanımlamak için 2 boyutlu dinin yanına "," 2. bir dizi tanımlanır ve [] aralarına alınır.
print(z)
print(z[0,0,0])
print(z[0,1,0])
print(z[1,1,1])
