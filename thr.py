import cv2

img=cv2.imread('photo.jpeg',cv2.IMREAD_GRAYSCALE)

_,th_binary=cv2.threshold(img,108,255,cv2.THRESH_BINARY)
_,th_binary_inv=cv2.threshold(img,108,255,cv2.THRESH_BINARY_INV)
_,th_trunc=cv2.threshold(img,108,255,cv2.THRESH_TRUNC)
_,th_tozero=cv2.threshold(img,108,255,cv2.THRESH_TOZERO)
_,th_tozero_inv=cv2.threshold(img,108,255,cv2.THRESH_TOZERO_INV)

cv2.imshow("original",img)
cv2.imshow("binary",th_binary)
cv2.imshow("binary inverse",th_binary_inv)
cv2.imshow("trunc",th_trunc)
cv2.imshow("To zero",th_tozero)
cv2.imshow("To zero inverse",th_tozero_inv)

cv2.waitKey(0)
cv2.destroyAllWindows()
