import cv2
import numpy as np

# Load the image
image_path = 'c:\\Users\\SHASHIDHAR\\Downloads\\opencv\\Coconut1-removebg.png'
image = cv2.imread(image_path)

if image is None:
    print("Error: Could not load image.")
else:
    # Resize the image for easier processing
    resized = cv2.resize(image, (400, 400))
    
    # Convert the image to grayscale
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Canny edge detection on the blurred image
    edges = cv2.Canny(blurred, threshold1=50, threshold2=150)
    
    # Create a mask to focus on the tree and person areas (you can adjust the region)
    mask = np.zeros_like(edges)
    
    # Manually select a region where the tree and person are located (adjust as needed)
    # For example, if you know the tree and person are in a specific area:
    # (x, y, width, height) define a region of interest (ROI)
    roi = (50, 50, 300, 300)  # Adjust this based on your image
    mask[roi[1]:roi[1]+roi[3], roi[0]:roi[0]+roi[2]] = 255  # Fill the mask for that region

    # Apply the mask to the edges
    edges_masked = cv2.bitwise_and(edges, edges, mask=mask)
    
    # Convert the edges back to a colored image to highlight them
    edges_colored = cv2.cvtColor(edges_masked, cv2.COLOR_GRAY2BGR)
    
    # Highlight the tree and person in red (you can change the color as needed)
    highlighted = resized.copy()
    highlighted[np.where((edges_colored != [0, 0, 0]).all(axis=2))] = [0, 0, 255]  # Red color
    
    # Show the original image, edges, and highlighted image
    cv2.imshow("Original Image", resized)
    cv2.imshow("Canny Edges", edges)
    cv2.imshow("Tree and Person Highlighted", highlighted)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Save the final highlighted image
    cv2.imwrite('tree_person_highlighted.jpg', highlighted)
