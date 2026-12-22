import cv2

image = cv2.imread('HSV_shift.png')
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

hue_shift = 60

hue_channel = hsv_image[:, :, 0]
hue_channel = (hue_channel + hue_shift) % 180
hsv_image[:, :, 0] = hue_channel

modified_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)

cv2.imshow('Original', image)
cv2.imshow('HSV', modified_image)
cv2.waitKey(0)
cv2.destroyAllWindows()