from PIL import Image
import numpy as np

# 🔐 Encode data into image
def encode_image(image_path, data, output_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    data += b'####'

    binary_data = ''.join(format(byte, '08b') for byte in data)
    pixels = np.array(img).flatten()

    # ✅ Capacity check
    if len(binary_data) > len(pixels):
        raise ValueError("Data too large to hide in this image")

    for i in range(len(binary_data)):
        pixels[i] = (pixels[i] & 254) | int(binary_data[i])

    new_pixels = pixels.reshape(np.array(img).shape)
    new_img = Image.fromarray(new_pixels.astype('uint8'), 'RGB')
    new_img.save(output_path)


# 🔓 Decode data from image
def decode_image(image_path):
    img = Image.open(image_path)
    pixels = np.array(img).flatten()

    binary_data = ""
    for i in range(len(pixels)):
        binary_data += str(pixels[i] & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    data = b""

    for byte in all_bytes:
        data += int(byte, 2).to_bytes(1, byteorder='big')
        if data[-4:] == b'####':
            break

    return data[:-4]