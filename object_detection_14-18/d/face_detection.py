import cv2

img = cv2.imread(r"object_detection_14-18\test_images\face.png")
face_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\frontalface.xml") #CascadeClassifier, Haar Cascade sınıflandırıcısını yükler. Haar Cascade, yüz tespiti için kullanılan bir algoritmadır. frontalface.xml, yüz tespiti için eğitilmiş bir modeldir. Bu model, yüzlerin özelliklerini tanımak için kullanılır. Bu model, yüzlerin gözlerini, burunlarını ve ağızlarını tanımak için eğitilmiştir. Bu model, yüzlerin farklı açılardan ve farklı ışık koşullarında tanınmasını sağlar.
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray_img, scaleFactor=1.3, minNeighbors=7) #detectMultiScale fonksiyonu, yüzleri tespit eder. scaleFactor, yüzlerin boyutunu küçültmek için kullanılan bir parametredir. minNeighbors, yüzlerin birbirine ne kadar yakın olması gerektiğini belirten bir parametredir. Bu parametreler, yüz tespitinin doğruluğunu etkiler.                                                   

for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2) #detectMultiScale fonksiyonu, yüzlerin koordinatlarını döner. Bu koordinatlar, yüzlerin bulunduğu dikdörtgenin sol üst köşesinin (x, y) koordinatları ve dikdörtgenin genişliği (w) ve yüksekliği (h) ile tanımlanır. cv2.rectangle fonksiyonu, bu koordinatları kullanarak yüzlerin bulunduğu bölgeyi yeşil bir dikdörtgenle çizer. 

cv2.imshow("Face Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()