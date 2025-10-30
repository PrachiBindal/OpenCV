import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
image=cv.imread("./images/cats.jpg")
blank=np.zeros(image.shape[:2],dtype='uint8')
gray=cv.cvtColor(image,cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)
#laplacian
lap=cv.Laplacian(gray,cv.CV_64F)
lap=np.uint8(np.absolute(lap))
cv.imshow("laplacian",lap)
#sobel
sobelx=cv.Sobel(gray,cv.CV_64F,1,0)
sobely=cv.Sobel(gray,cv.CV_64F,0,1)
# to combine both sobel
combined_sobel=cv.bitwise_or(sobelx,sobely)
cv.imshow("SObel X",sobelx)
cv.imshow("Sobel Y",sobely)
cv.imshow("combined sobel",combined_sobel)

cv.waitKey(0)