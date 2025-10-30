import cv2 as cv
import numpy as np
#reading images
img =cv.imread("./images/cat.jpg")
cv.imshow('Cat',img)
cv.waitKey(0)
#reading videos
video=cv.VideoCapture("./videos/dog.mp4")
while True:
    isTrue, frame=video.read()
    cv.imshow('Video',frame)
    if(cv.waitKey(20)& 0xFF==ord('d')):
        break
video.release()  
cv.destroyAllWindows() 
    
cv.waitKey(0)
cv.destroyAllWindows() 
    