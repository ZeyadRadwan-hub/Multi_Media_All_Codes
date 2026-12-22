import cv2

def RLE_Image(data):
    result = ' '
    count = 1
    
    for i in range(1,len(data)):
        if data[i]==data[i-1]:
            count+=1
        else:
            result += str(count) + ',' + str(data[i-1])+ ' '
            count = 1
    if len(data)>0:
        result +=str(count) + ','+str(data[i-1])
    return result

image = cv2.imread('RLE.png',0)
data = image.flatten()

Encoding = RLE_Image(data)
print('Before: ',len(data))
print('After: ',len(Encoding))