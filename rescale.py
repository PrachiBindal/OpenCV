import cv2 as cv
import numpy as np
img =cv.imread("./images/cat.jpg")
# rescale images and videos
def rescaleFrame(frame,scale=0.2):
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimensions=(width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)
# for video rescaling
video=cv.VideoCapture("./videos/kitten.mp4")
while True:
    isTrue,frame=video.read()
    frame_resized=rescaleFrame(frame)
    cv.imshow('Video',frame_resized)
    if(cv.waitKey(20)& 0xFF==ord('d')):
        break
video.release()  
# for image rescaling
resized_image=rescaleFrame(img,scale=0.2)
cv.imshow('Image',resized_image)
# using capture.set method it is only used for live videos
video=cv.VideoCapture("./videos/kitten.mp4")
def changeRes(width,height):
    video.set(3,width)
    video.set(4,height)
changeRes(6000,5000)
while True:
    isTrue,frame=video.read()
    cv.imshow('Video',frame)
    if(cv.waitKey(20)& 0xFF==ord('d')):
        break
video.release()  
cv.waitKey(0)
cv.destroyAllWindows()