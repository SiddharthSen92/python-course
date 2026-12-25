import cv2
print(cv2.__version__)
image=cv2.imread("marioimage.jpg")
cv2.namedWindow('load',cv2.WINDOW_NORMAL)
cv2.resizeWindow('load',800,500)
cv2.imshow('load',image)