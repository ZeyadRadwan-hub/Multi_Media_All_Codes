import cv2

grayscale_image = cv2.imread('8To24.png',cv2.IMREAD_GRAYSCALE)

rgp_image = cv2.cvtColor(grayscale_image,cv2.COLOR_GRAY2RGB)

rgp_image [:,:,0]=0
rgp_image [:,:,1]=0

bgr_image = cv2.cvtColor(rgp_image,cv2.COLOR_RGB2BGR)

cv2.imshow('Gray Scale',grayscale_image)
cv2.imshow('24-bit RGB Image',bgr_image)
cv2.waitKey(0)
cv2.destroyAllWindows()