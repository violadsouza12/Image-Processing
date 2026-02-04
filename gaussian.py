import cv2

# Load the grayscale image
image = cv2.imread('c:\\Users\\SHASHIDHAR\\Downloads\\opencv\\grayscale_image.jpg')

if image is None:
    print("Error: Image not found or path is incorrect")
else:
    # Resize the image to 400x400
    resized_image = cv2.resize(image, (400, 400))
    
    # Apply Gaussian blur with a kernel size of (5, 5)
    blurred_image = cv2.GaussianBlur(resized_image, (5, 5), 0)
    
    # Convert the blurred image to grayscale
    gray_image = cv2.cvtColor(blurred_image, cv2.COLOR_BGR2GRAY)
    
    # Display the resized, blurred image
    cv2.imshow('Resized and Blurred Color Image', blurred_image)
    
    # Display the grayscale image after blurring
    cv2.imshow('Grayscale Image', gray_image)
    
    # Wait for a key press and then close all windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    # Save the grayscale image after blur
    cv2.imwrite('grayscale_image.jpg', gray_image)
