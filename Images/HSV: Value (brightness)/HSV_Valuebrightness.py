import cv2
import numpy as np

image = cv2.imread('HSV_Bright.png')
hsv_image = cv2.cvtColor(image,cv2.COLOR_BGR2HSV)

value_adj = 100
value_channel = hsv_image[:,:,2]
value_channel = np.clip(value_channel + value_adj,a_max=255 ,a_min=0)

hsv_image[:,:,2] = value_channel
hsv_image_show = cv2.cvtColor(hsv_image,cv2.COLOR_HSV2BGR)

cv2.imshow('Original',image)
cv2.imshow('HSV',hsv_image_show)
cv2.waitKey(0)
cv2.destroyAllWindows()