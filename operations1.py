import cv2
import numpy as np
img1 = cv2.imread("monkey.png", 1)
print(img1.shape)
img2 = cv2.imread("gorilla.png", 1)
resultimg = cv2.addWeighted(img1, 0.8, img2, 0.2, 1)
cv2.imwrite("monkeyfull3.png", resultimg)
cv2.imshow("Image Full", resultimg)
cv2.waitKey(0)

difimg = cv2.subtract(img1, img2)
cv2.imwrite("monkeydif3.png", difimg)
cv2.imshow("Image Full", difimg)
cv2.waitKey(0)

resizedmonkey = cv2.resize(img1, (500, 1000))
cv2.imwrite("monkeyresize.png", resizedmonkey)
cv2.imshow("Image Full", resizedmonkey)
cv2.waitKey(0)
kernel = np.ones((5, 5), np.uint8())
print(kernel)
eroded = cv2.erode(img2, kernel)
cv2.imwrite("eroded1.png", eroded)
cv2.imshow("Eroded img", eroded)
cv2.waitKey(0)

gaussianblur = cv2.GaussianBlur(img2, (7,7), 1)
cv2.imwrite("gblur.png", gaussianblur)
cv2.imshow("gblur img", gaussianblur)
cv2.waitKey(0)

