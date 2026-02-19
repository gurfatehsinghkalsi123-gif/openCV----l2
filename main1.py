import cv2
import matplotlib.pyplot as plt

image = cv2.imread("color.jpg")

image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(image_rgb)
plt.title('RGB IMAGE')
plt.show()

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(gray_image, cmap='gray')
plt.title('grayscale image')
plt.show()

cropped_image = image[1250:1500, 200:400]
cropped_rgb = cv2.cvtColor(cropped_image, cv2.COLOR_BGR2GRAY)
plt.imshow(cropped_rgb)
plt.title("cropped region")
plt.show()
