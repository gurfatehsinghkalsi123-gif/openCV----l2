from PIL import Image, ImageEnhance

def rotate_image(image, angle):
    return image.rotate(angle, expand=True)

def crop_image(image, left, top, right, bottom):
    return image.crop((left, top, right, bottom))

def adjust_brightness(image, factor):
    enhancer = ImageEnhance.Brightness(image)
    return enhancer.enhance(factor)

def transform_image(image, new_size):
    resized = image.resize(new_size)
    flipped = resized.transpose(Image.FLIP_LEFT_RIGHT)
    return flipped

def main():
    image_path = "color.jpg" \
    
    image = Image.open(image_path)

    rotated = rotate_image(image, 45)
    rotated.save("output_rotated.jpg")

    width, height = image.size
    cropped = crop_image(image, width//4, height//4, 3*width//4, 3*height//4)
    cropped.save("output_cropped.jpg")

    brightened = adjust_brightness(image, 1.5)
    brightened.save("output_brightness.jpg")

    transformed = transform_image(image, (300, 300))
    transformed.save("output_transformed.jpg")

    print("Image manipulation completed successfully")

if __name__ == "__main__":
    main()