import cv2
import numpy as np

img = cv2.imread("shapes.png")

if img is None:
    print("Error: Image not found. Check the image path")
    exit()

cv2.imshow("Original Image", img)
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow("HSV Image", hsv_img)

lower_blue = np.array([65, 0, 0])
upper_blue = np.array([110, 255, 255])
mask = cv2.inRange(hsv_img, lower_blue, upper_blue)
cv2.imshow("Blue Color Mask", mask)
result = cv2.bitwise_and(img, img, mask = mask)
cv2.imshow("Blue Color Detection", result)

lower_red = np.array([0, 100, 20])
upper_red = np.array([10, 255, 255])
mask = cv2.inRange(hsv_img, lower_red, upper_red)
cv2.imshow("Red Color Mask", mask)
result = cv2.bitwise_and(img, img, mask = mask)
cv2.imshow("Red Color Detection", result)

lower_yellow = np.array([20, 100, 100])
upper_yellow = np.array([30, 255, 255])
mask = cv2.inRange(hsv_img, lower_yellow, upper_yellow)
cv2.imshow("Yellow Color Mask", mask)
result = cv2.bitwise_and(img, img, mask = mask)
cv2.imshow("Yellow Color Detection", result)

lower_green = np.array([50, 100, 100])
upper_green = np.array([75, 255, 255])
mask = cv2.inRange(hsv_img, lower_green, upper_green)
cv2.imshow("Green Color Mask", mask)
result = cv2.bitwise_and(img, img, mask = mask)
cv2.imshow("Green Color Detection", result)

cv2.waitKey(0)
cv2.destroyAllWindows()