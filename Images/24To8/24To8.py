import cv2

image = cv2.imread('24To8.png')
gray_scale = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

cv2.imshow('Original',image)
cv2.imshow('Gray Scale',gray_scale)
cv2.waitKey(0)
cv2.destroyAllWindows()