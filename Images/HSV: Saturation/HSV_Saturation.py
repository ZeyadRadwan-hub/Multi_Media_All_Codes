import cv2
import numpy as np

image = cv2.imread('saturation.png')
HSV_Sat_image = cv2.cvtColor(image,cv2.COLOR_BGR2HSV)

sat_channel = HSV_Sat_image[:,:,1]

multi = 3.0

sat_channel = np.clip(sat_channel*multi,0,255)
HSV_Sat_image[:,:,1] = sat_channel

hsv_image_show = cv2.cvtColor(HSV_Sat_image,cv2.COLOR_HSV2BGR)

cv2.imshow('Original',image)
cv2.imshow('HSV',hsv_image_show)
cv2.waitKey(0)
cv2.destroyAllWindows()