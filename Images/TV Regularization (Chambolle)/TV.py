import cv2
from skimage.restoration import denoise_tv_chambolle as dtc

image = cv2.imread('tv.png',cv2.IMREAD_GRAYSCALE)
lambda_reg = 0.9
tv_denoise_image = dtc(image,weight=lambda_reg)
cv2.imshow("original ", image)
cv2.imshow("tv_denoised_image ", tv_denoise_image)
cv2.waitKey(0)
cv2.destroyAllWindows()