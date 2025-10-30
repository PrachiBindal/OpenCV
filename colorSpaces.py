import cv2 as cv
import matplotlib.pyplot as plt
#open cv reads color in BGR blue green red format
image=cv.imread("./images/park.jpg")
cv.imshow("image",image)
#matlib it displays different color code
plt.imshow(image)
plt.show()
grey=cv.cvtColor(image,cv.COLOR_BGR2GRAY)
cv.imshow("gray Image",grey)
#BGR to HSV
hsv=cv.cvtColor(image,cv.COLOR_BGR2HSV)
cv.imshow("hsv Image",hsv)
# BGR to LAB
lab=cv.cvtColor(image,cv.COLOR_BGR2LAB)
cv.imshow("lab Image",lab)
cv.waitKey(0)
cv.destroyAllWindows()