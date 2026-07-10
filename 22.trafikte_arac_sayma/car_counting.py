import cv2
import numpy as np  

vid = cv2.VideoCapture(r'22.trafikte_arac_sayma\traffic.avi')
bachsub = cv2.createBackgroundSubtractorMOG2(history=100, varThreshold=40) # arka plan çıkarıcı oluştur

c = 0 # sayaç

while True:
    ret, frame = vid.read() # video akışından kareleri oku
    if ret:
        fgmask = bachsub.apply(frame) # arka plan çıkarıcıyı uygula
        cv2.line(frame,(50,0),(50,300),(0,255,0),2) # sayma çizgisi çiz
        cv2.line(frame,(70,0),(70,300),(0,255,0),2) 
        
        contours,hierarchy = cv2.findContours(fgmask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE) # konturları bul
        try : hierarchy = hierarchy[0] 
        except : hierarchy = []
        
        for contour, hier in zip(contours, hierarchy):
            (x,y,w,h) = cv2.boundingRect(contour) # konturun çevresine dikdörtgen çiz
            if w > 40 and h > 40: # eğer dikdörtgenin genişliği ve yüksekliği belirli bir değerden büyükse
                cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2) # dikdörtgeni çiz
                if x > 50 and x < 70: # eğer dikdörtgen sayma çizgisini kesiyorsa
                    c += 1 # sayacı artır
        cv2.putText(frame, "Arac Sayisi: "+str(c), (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2, cv2.LINE_AA) # araç sayısını ekrana yazdır
        
        cv2.imshow('Car Counter', frame) # video akışını göster
        cv2.imshow('Foreground Mask', fgmask) # foreground mask'ı göster
        
        
        if cv2.waitKey(30) & 0xFF == ord('q'):
            break



vid.release() 
cv2.destroyAllWindows() 
        