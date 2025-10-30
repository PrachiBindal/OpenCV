import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
image=cv.imread("./images/group 1.jpg")
blank=np.zeros(image.shape[:2],dtype='uint8')
gray=cv.cvtColor(image,cv.COLOR_BGR2GRAY)

cv.waitKey(0)