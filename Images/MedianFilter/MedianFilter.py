import cv2

image = cv2.imread('image.jpeg')

denoise_image = cv2.medianBlur(image,ksize=9)

cv2.imshow('Orenginal',image)
cv2.imshow('Median Blur',denoise_image)
cv2.imwrite('MedianBlur.jpeg',denoise_image)
cv2.waitKey(0)
cv2.destroyAllWindows()