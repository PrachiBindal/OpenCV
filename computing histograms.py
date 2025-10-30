import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
image=cv.imread("./images/cats.jpg")
grey=cv.cvtColor(image,cv.COLOR_BGR2GRAY)
blank=np.zeros(image.shape[:2],dtype='uint8')
circle=cv.circle(blank,(image.shape[1]//2,image.shape[0]//2),100,255,-1)
mask=cv.bitwise_and(grey,grey,mask=circle)
#grayscale Histogram
#histogram always takes list and 0 is used for gray we didn't take any mask i.e any specific area
gray_hist=cv.calcHist([grey],[0],mask,[256],[0,256]) 
plt.figure()
plt.title('color Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
plt.xlim([0,256])
plt.plot(gray_hist)

#color histograms
colors=('b','g','r')
for i,col in enumerate(colors):
    hist=cv.calcHist([image],[i],mask,[256],[0,256])
    plt.plot(hist,color=col)
plt.show()    
cv.waitKey(0)