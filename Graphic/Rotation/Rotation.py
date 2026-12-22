import cv2
import numpy as np 

image = np.ones((300,300,3),np.uint8)*255

cv2.rectangle(image,(100,100),(200,200),(0,255,0),-1)
rotated = cv2.warpAffine(image,cv2.getRotationMatrix2D((150,150),60,1),(300,300))

cv2.imshow('Original',image)
cv2.imshow('Rotated',rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()