import cv2

# Load image
image = cv2.imread("sample/20250207_014728.jpg")
roi = cv2.selectROI("Select ROI", image, showCrosshair=True, fromCenter=False)

# Crop selected region
cropped = image[int(roi[1]):int(roi[1]+roi[3]), int(roi[0]):int(roi[0]+roi[2])]

cv2.imwrite("cropped_manual.jpg", cropped)
cv2.imshow("Cropped Image", cropped)
cv2.waitKey(0)
cv2.destroyAllWindows()
