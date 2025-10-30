import cv2 as cv
import numpy as np
image=cv.imread("./images/cats.jpg")
# cv.imshow("image",image)
def rescaleFrame(frame,scale=0.2):
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimensions=(width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)
resized_image=rescaleFrame(image,scale=0.6)
cv.imshow("resized image",resized_image)
#there are three types of blurring :average,median,gaussian,bilateral
# Average_blur=cv.blur(resized_image,(7,7))
# cv.imshow("average_blur",Average_blur)
# GaussianBlur=cv.GaussianBlur(resized_image,(7,7),0)
# cv.imshow("Gaussianblur",GaussianBlur)
# MedianBlur=cv.medianBlur(resized_image,7)
# cv.imshow("MedianBlur",MedianBlur)
#bilateral
#edges will be there
bilateral=cv.bilateralFilter(resized_image,15,35,15)
cv.imshow("bilateral",bilateral)
cv.waitKey(0)