import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
image=cv.imread("./images/group 1.jpg")
blank=np.zeros(image.shape[:2],dtype='uint8')
gray=cv.cvtColor(image,cv.COLOR_BGR2GRAY)
#simple thresholding
threshold,thresh=cv.threshold(gray,150,255,cv.THRESH_BINARY) #here 150 is threshold value whereas 255 is max value
cv.imshow('simple threshold',thresh)
threshold,thresh_inv=cv.threshold(gray,150,255,cv.THRESH_BINARY_INV)
cv.imshow("simple thresh inverse",thresh_inv)
#adaptive threshold
#this time we don't have to give thresholding value it will automatically detect appropriate value
adaptive_thresh=cv.adaptiveThreshold(gray,255,cv.ADAPTIVE_THRESH_MEAN_C,cv.THRESH_BINARY,13,6)
cv.imshow("Adaptive Threshold",adaptive_thresh)

cv.waitKey(0)