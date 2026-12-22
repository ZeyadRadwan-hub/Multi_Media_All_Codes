import cv2
import matplotlib.pyplot as plt 
from skimage.feature import local_binary_pattern

image = cv2.imread('LBP.png',0)
lbp = local_binary_pattern(image,8,1,method='uniform')

plt.subplot(131)
plt.imshow(image,cmap = 'gray')
plt.title('Original')

plt.subplot(132)
plt.imshow(lbp,cmap='gray')
plt.title('LBP')

plt.subplot(133)
plt.hist(lbp.ravel(),bins=range(11),density=True)
plt.title('Normalized Histogram')

plt.show()