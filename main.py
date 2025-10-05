import cv2
import numpy as np
import random
import os

k = 7
n = 7

input_image_path = 'xray_sample.jpeg'

output_dir = 'vc_Shares'
os.makedirs(output_dir, exist_ok=True)

def load_and_binarize(image_path, thresh=128):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(f"Image not found or cannot be read at path: {image_path}")
    _, binary = cv2.threshold(img, thresh, 255, cv2.THRESH_BINARY)
    return binary

def generate_basis_matrices():
    patterns = [
        np.array([[0, 255], [255, 0]], dtype=np.uint8),
        np.array([[255, 0], [0, 255]], dtype=np.uint8)
    ]
    return patterns

def generate_shares(binary_img, k, n, patterns):
    height, width = binary_img.shape
    shares = [np.zeros((height*2, width*2), dtype=np.uint8) for _ in range(n)]

    for y in range(height):
        for x in range(width):
            pixel = binary_img[y, x]
            pattern_choice = random.randint(0, 1)
            
            if pixel == 0:
                pattern = patterns[pattern_choice]
                for share_idx in range(n):
                    shares[share_idx][y*2:y*2+2, x*2:x*2+2] = pattern
            else:
                for share_idx in range(n):
                    random_pattern = random.randint(0, 1)
                    shares[share_idx][y*2:y*2+2, x*2:x*2+2] = patterns[random_pattern]
    
    return shares

def reconstruct_image(shares_subset):
    combined = np.zeros_like(shares_subset[0])
    for share in shares_subset:
        inverted_share = 255 - share
        combined = cv2.bitwise_or(combined, inverted_share)
    
    height, width = combined.shape
    recon = np.zeros((height//2, width//2), dtype=np.uint8)
    for y in range(0, height, 2):
        for x in range(0, width, 2):
            block = combined[y:y+2, x:x+2]
            black_pixels = np.sum(block == 0)
            recon[y//2, x//2] = 0 if black_pixels >= 2 else 255
    return recon

if __name__ == '__main__':
    print('Loading and binarizing image...')
    binary_img = load_and_binarize(input_image_path)

    print(f'Generating shares with (k={k}, n={n}) threshold VC...')
    patterns = generate_basis_matrices()

    shares = generate_shares(binary_img, k, n, patterns)

    print(f'Saving shares to "{output_dir}" folder...')
    for i, share in enumerate(shares):
        cv2.imwrite(os.path.join(output_dir, f'share_{i+1}.jpeg'), share)

    print('All shares saved!')

    cv2.imwrite(os.path.join(output_dir, 'original_binary.jpeg'), binary_img)
    
    sample_indices = list(range(n))
    selected_shares = [shares[idx] for idx in sample_indices]
    recon_img = reconstruct_image(selected_shares)

    total_pixels = binary_img.shape[0] * binary_img.shape[1]
    matches = np.sum(recon_img == binary_img)
    accuracy = (matches / total_pixels) * 100
    
    print(f'Reconstruction using shares {sample_indices}:')
    print(f'Accuracy: {accuracy:.1f}% ({matches}/{total_pixels} pixels match)')

    cv2.imwrite(os.path.join(output_dir, 'reconstructed.jpeg'), recon_img)
    print('Original binary and reconstructed images saved!')
