import cv2 as cv

img = cv.imread('Images/Lenna_(test_image).png')
img_gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY) # Convert to Grayscale
T, img_bin = cv.threshold(img_gray, 140, 255, cv.THRESH_BINARY)

cv.imshow('Original Image', img)
cv.imshow('Grayscale Image', img_gray)
cv.imshow('Binary Image', img_bin)
cv.waitKey(0)
