import cv2

image = cv2.imread('Resize.png')
resize = cv2.resize(image,dsize=None,fx=0.5,fy=0.5)

cv2.imshow('Original',image)
cv2.imshow('Resize',resize)
cv2.waitKey(0)
cv2.destroyAllWindows()