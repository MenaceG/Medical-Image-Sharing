# Visual Cryptography Code Documentation

## Code Structure and Comments

### Lines 1-4: Import Libraries
```python
import cv2
import numpy as np
import random
import os
```
- cv2: OpenCV for image processing
- numpy: Array operations and mathematical functions
- random: Random number generation for pattern selection
- os: File system operations

### Lines 6-8: Parameters Configuration
```python
k = 7     # threshold number of shares needed
n = 7     # total number of shares
```
- k: Number of shares required for reconstruction
- n: Total number of shares to generate

### Lines 10-13: File Paths and Directory Setup
```python
input_image_path = 'xray_sample.jpeg'
output_dir = 'vc_Shares'
os.makedirs(output_dir, exist_ok=True)
```
- Sets input image path
- Creates output directory for shares
- exist_ok=True prevents error if directory already exists

### Lines 15-21: Image Loading and Binarization Function
```python
def load_and_binarize(image_path, thresh=128):
```
- Loads image in grayscale mode
- Applies binary thresholding (pixels become 0 or 255)
- thresh=128: threshold value for binarization
- Raises FileNotFoundError if image not found

### Lines 26-33: Basis Pattern Generation
```python
def generate_basis_matrices():
```
- Creates two 2x2 patterns for visual cryptography
- Pattern A: checkerboard starting with black
- Pattern B: complement of Pattern A
- Each pattern has equal black and white pixels (2 each)

### Lines 38-58: Share Generation Function
```python
def generate_shares(binary_img, k, n, patterns):
```
- Creates n shares from binary image
- Each pixel expands to 2x2 pattern block
- For black pixels (0): all shares get same random pattern
- For white pixels (255): each share gets random pattern
- Output shares are 2x larger in each dimension

### Lines 60-75: Image Reconstruction Function
```python
def reconstruct_image(shares_subset):
```
- Combines multiple shares to reconstruct original
- Uses OR operation after color inversion
- Simulates overlaying transparent sheets
- Converts 2x2 blocks back to single pixels
- Pixel is black if ≥2 pixels in block are black

### Lines 77-79: Image Loading and Binarization
```python
binary_img = load_and_binarize(input_image_path)
```
- Loads and processes the input X-ray image

### Lines 81-84: Share Generation Process
```python
patterns = generate_basis_matrices()
shares = generate_shares(binary_img, k, n, patterns)
```
- Creates basis patterns
- Generates 7 shares from binary image

### Lines 86-90: Share Saving
```python
for i, share in enumerate(shares):
    cv2.imwrite(os.path.join(output_dir, f'share_{i+1}.jpeg'), share)
```
- Saves each share as separate JPEG file
- Files named: share_1.jpeg, share_2.jpeg, etc.

### Lines 93-94: Original Image Backup
```python
cv2.imwrite(os.path.join(output_dir, 'original_binary.jpeg'), binary_img)
```
- Saves binarized original for comparison

### Lines 96-99: Reconstruction Testing
```python
sample_indices = list(range(n))
selected_shares = [shares[idx] for idx in sample_indices]
recon_img = reconstruct_image(selected_shares)
```
- Uses all 7 shares for reconstruction
- Tests the visual cryptography process

### Lines 101-107: Accuracy Calculation
```python
total_pixels = binary_img.shape[0] * binary_img.shape[1]
matches = np.sum(recon_img == binary_img)
accuracy = (matches / total_pixels) * 100
```
- Compares reconstructed image with original
- Calculates percentage of matching pixels
- Reports reconstruction accuracy

### Lines 112-113: Final Output
```python
cv2.imwrite(os.path.join(output_dir, 'reconstructed.jpeg'), recon_img)
```
- Saves reconstructed image for verification

## Key Algorithms Used

1. **Binary Thresholding**: Converts grayscale to black/white
2. **Visual Cryptography**: Splits image into noise-like shares
3. **Pattern-based Encoding**: Uses 2x2 pixel patterns
4. **OR Operation**: Combines shares for reconstruction
5. **Pixel Expansion**: Each pixel becomes 2x2 block