import cv2
image = cv2.imread('Brightness&Contrast.png')
cv2.imshow('Original Image',image)
aplfa = 2
beta = 100
adj = cv2.convertScaleAbs(image,alpha=aplfa,beta=beta)
cv2.imshow('Adjusted Image',adj)
cv2.waitKey(0)
cv2.destroyAllWindows()