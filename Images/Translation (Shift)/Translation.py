import cv2
import numpy as np

image = cv2.imread('Tranlation.png')
cv2.imshow('Original',image)

rows, cols = image.shape[:2]

X_asx = 100 
Y_asx = 50

translation_matrix = np.float32([[1,0,X_asx],[0,1,Y_asx]])
translation_image = cv2.warpAffine(image,translation_matrix,(cols,rows))

cv2.imshow('Translation image',translation_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
