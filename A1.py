import cv2
image = cv2.imread("anneef-pond-4806126_1920.jpg")
cv2.imshow("Original Image", image)
cv2.waitKey(0)
resized = cv2.resize(image, (0, 0), fx=0.5, fy=0.5)
cv2.imshow("Resized Image", resized)
cv2.waitKey(0)
cv2.imwrite("resized_output.jpg", resized)
cv2.destroyAllWindows()