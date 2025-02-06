import click
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
from datetime import datetime

# Ensuring directory exists
save_dir = './sample'

def detect():
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    # Capture an image
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise Exception("Could not open camera")

    # Read a frame from the camera
    ret, frame = cap.read()
    cap.release()  # Always release the capture when done

    if not ret:
        raise Exception("Failed to capture image")

    # Create a timestamped filename and save the image
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(save_dir, f"{timestamp}.jpg")
    cv2.imwrite(filename, frame)

    # Load the image
    image_path = filename
    image = cv2.imread(image_path)
    if image is None:
        raise Exception(f"Failed to load image from {image_path}")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply GaussianBlur to reduce noise and improve edge detection
    blurred = cv2.GaussianBlur(gray, (9, 9), 10)

    # Use HoughCircles to detect circles
    circles = cv2.HoughCircles(blurred, cv2.HOUGH_GRADIENT, dp=1.2, minDist=100, param1=50, param2=60, minRadius=50, maxRadius=120)

    # If circles are detected, draw them
    if circles is not None:
        circles = np.uint16(np.around(circles))
        print(f"Detected circles: {circles.shape[1]}")
        click.echo(circles.shape[1])
        for i in circles[0, :]:
            # Draw the outer circle
            cv2.circle(image, (i[0], i[1]), i[2], (0, 255, 0), 3)
            # Draw the center of the circle
            cv2.circle(image, (i[0], i[1]), 3, (0, 0, 255), -1)
            # Put the radius text near the center
            cv2.putText(image, f"R: {i[2]}", (i[0] - 20, i[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

    # Convert the image to RGB for displaying with matplotlib
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Show the image
    # plt.figure(figsize=(10, 8))
    # plt.imshow(image_rgb)
    # plt.axis('off')
    # plt.show()

# Run detection
detect()
