import cv2 as cv
import numpy as np
blank=np.zeros((400,400),dtype='uint8')
rectangle=cv.rectangle(blank.copy(),(30,30),(370,370),255,-1)
circle=cv.circle(blank.copy(),(200,200),200,255,-1)
cv.imshow("rectangle",rectangle)
cv.imshow("circle",circle)
#bitwise And
BITand=cv.bitwise_and(rectangle,circle)
cv.imshow("BITAND",BITand)
#bitwise or
BITor=cv.bitwise_or(rectangle,circle)
cv.imshow("BITOR",BITor)
#bitwise XOR non intersecting region
BITxor=cv.bitwise_xor(rectangle,circle)
cv.imshow("bitwiseXor",BITxor)
#bitwise not
BITnot=cv.bitwise_not(rectangle)
cv.imshow("BITWISENOT",BITnot) 
cv.waitKey(0)