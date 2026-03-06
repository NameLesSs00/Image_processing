import cv2

image_path = 'assigment_1_image.png'
img = cv2.imread(image_path)
placeholder = cv2.imread('placeHolder.jpg')

original_height, original_width = img.shape[:2]

crop_top = 150
img = img[crop_top:original_height, 0:original_width]
height, width = img.shape[:2]

gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

top_crop = img[0:250, 0:width]

p_h, p_w = 380, 320
placeholder_resized = cv2.resize(placeholder, (p_w, p_h))

x_offset = int((width - p_w) / 2)
y_offset = 320

img[y_offset:y_offset+p_h, x_offset:x_offset+p_w] = placeholder_resized

font = cv2.FONT_HERSHEY_SIMPLEX
text = "9999"
font_scale = 1.8
thickness = 3
text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]

text_x = int((width - text_size[0]) / 2)
text_y = 830

cv2.putText(img, text, (text_x, text_y), font, font_scale, (0, 255, 0), thickness, cv2.LINE_AA)

cv2.imshow('Original Template', img)
cv2.imshow('Grayscale Version', gray_img)
cv2.imshow('Top Section Crop', top_crop)

output_filename = 'Paul_Samy_ID.jpg'
cv2.imwrite(output_filename, img)

gray_filename = 'Paul_Samy_ID_Gray.jpg'
cv2.imwrite(gray_filename, gray_img)

print(f"Success! Final Resolution: {width}x{height}")
print(f"Saved: {output_filename}")
print(f"Saved: {gray_filename}")

cv2.waitKey(0)
cv2.destroyAllWindows()