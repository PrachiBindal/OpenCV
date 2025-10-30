import cv2 as cv
import numpy as np
#how to draw and write images
blank=np.zeros((500,500,3),dtype='uint8')
cv.imshow('blank',blank)
#height width and no. of colour channels
# blank[200:300,200:300]=255,255,255 #for specific area otherwise use :
cv.rectangle(blank,(0,0),(250,250),(250,250,250),thickness=-1) #instead of -1 we can use cv.FILLED
# instead of (0,0),(250,250) we can use (blank.shape[1]//2,blank.shape[0]//2)
cv.imshow('Rectangle',blank)
cv.circle(blank,(250,250),40,(0,255,0),thickness=-1)
cv.imshow('circle',blank)
cv.line(blank,(0,0),(blank.shape[1]//2,blank.shape[0]//2),(250,0,250),thickness=3)
cv.imshow('Line',blank)
# for writting text
cv.putText(blank,'Hello my name is Prachi ',(220,240),cv.FONT_HERSHEY_TRIPLEX,1.0,(0,0,255),2)
cv.imshow('Text',blank)   
cv.waitKey(0)
cv.destroyAllWindows()