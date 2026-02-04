import cv2
import numpy as np
image = cv2.imread('c:\\Users\\SHASHIDHAR\\Downloads\\opencv\\canny Edges.png')
if image is None:
    print("Error: Could not load image.")
else:
      resized = cv2.resize(image, (500, 500))
      gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
      blurred = cv2.GaussianBlur(gray, (5, 5), 0)
      edges = cv2.Canny(blurred, 50, 150)
      contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
      contour_image = resized.copy()
      cv2.drawContours(contour_image, contours, -1, (0, 255, 0), 2)  # Green outer lines
      cv2.imshow("Original", resized)
      cv2.imshow("Outer Lines (Contours)", contour_image)
      cv2.waitKey(0)
      cv2.destroyAllWindows()
      cv2.imwrite('tree_outer_lines.jpg', contour_image)
