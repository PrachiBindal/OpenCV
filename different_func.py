import cv2 as cv
import numpy as np
img=cv.imread("./images/park.jpg")
#translate
def translate(img,x,y):
    transMat=np.float32([[1,0,x],[0,1,y]])
    dimensions=(img.shape[1],img.shape[0]) #1 for width 0 for height
    return cv.warpAffine(img,transMat,dimensions)
    # if x is + shift right
translated=translate(img,100,100)
cv.imshow("translated",translated)


#rotation
def rotate(img,angle,rotPoint=None):
    (height,width)=img.shape[:2]
    if rotPoint is None:
        rotPoint=(width//2,height//2)
    rotMat=cv.getRotationMatrix2D(rotPoint,angle,1.0)   
    return cv.warpAffine(img,rotMat,(width,height)) 
rotated=rotate(img,-45)
cv.imshow("rotated",rotated)
#flipping
flipped=cv.flip(img,-1)
cv.imshow("flipped",flipped)

cv.waitKey(0)