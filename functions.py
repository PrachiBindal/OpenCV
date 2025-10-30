#converting image to greyScale
import cv2 as cv
img=cv.imread("./images/park.jpg")
cv.imshow('image',img)
grey=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('Grey',grey)
#how to blur image
# blur=cv.GaussianBlur(img,(7,7),cv.BORDER_DEFAULT)
# cv.imshow("blur",blur)
# #edge cascade
# cany=cv.Canny(blur,125,175)
# cv.imshow('Cany',cany)
# #how to dilate image basically increase border thickness
# Dilate=cv.dilate(cany,(7,7),iterations=3)
# cv.imshow('Dilated',Dilate)
# # eroding images basically gets back to normal pixel
# eroded=cv.erode(Dilate,(3,3),iterations=2)
# cv.imshow('Eroded',eroded)
# how to resize image
resized=cv.resize(img,(500,500))
cv.imshow("resized",resized)
#interpolation =cv.INTER_CUBIC and LINEAR is used for enlarged and linear for smaller
croped=img[50:200,200:300]
cv.imshow("croped",croped)
cv.waitKey(0)