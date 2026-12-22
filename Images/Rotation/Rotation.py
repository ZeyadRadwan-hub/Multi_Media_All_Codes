import cv2
import imutils

image = cv2.imread('Rotation.png')
rotetd = imutils.rotate(image=image,angle=180)

cv2.imshow('Orignal',image)
cv2.imshow('Rotated',rotetd)
cv2.waitKey(0)
cv2.destroyAllWindows()