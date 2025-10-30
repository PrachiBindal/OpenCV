import cv2 as cv
import numpy as np
image=cv.imread("./images/cats.jpg")
cv.imshow("Images",image)
blank=np.zeros(image.shape[:2],dtype='uint8')
musk=cv.circle(blank,(image.shape[1]//2+45,image.shape[0]//2),100,255,-1)
cv.imshow("musk",musk)
masked_image=cv.bitwise_and(image,image,mask=musk)
cv.imshow("Masked Image",masked_image)

cv.waitKey(0)