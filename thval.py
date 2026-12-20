import cv2

img=cv2.imread("photo.jpeg",0)

#otsu's thresholding

ret,thresh_img=cv2.threshold(img,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
print("Optimal Threshold value:",ret)
