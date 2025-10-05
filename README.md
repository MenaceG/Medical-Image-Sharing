# Visual Cryptography Image Sharing

A Python implementation of visual cryptography that splits a binary image into multiple shares, allowing secure image reconstruction when shares are combined.

## Overview

This program implements a (k,n) threshold visual cryptography scheme where:
- **k = 7**: Number of shares required for reconstruction
- **n = 7**: Total number of shares generated

The system converts an input image into noise-like shares that reveal the original image when overlaid together, providing a form of secret sharing for visual data.

## Features

- **Image Binarization**: Converts grayscale images to black and white
- **Share Generation**: Creates 7 individual shares from the input image
- **Visual Reconstruction**: Combines shares to recover the original image
- **Accuracy Measurement**: Calculates reconstruction quality
- **Automatic Processing**: Complete pipeline from input to output

## Requirements

```bash
pip install opencv-python numpy
```

## Usage

1. Place your input image as `xray_sample.jpeg` in the project directory
2. Run the program:
   ```bash
   python main.py
   ```
3. Check the `vc_Shares` folder for generated outputs

## Input/Output

### Input
- `xray_sample.jpeg`: Source image (grayscale recommended)

### Output Files (in `vc_Shares/` folder)
- `share_1.jpeg` to `share_7.jpeg`: Individual cryptographic shares
- `original_binary.jpeg`: Binarized version of input image
- `reconstructed.jpeg`: Image reconstructed from all shares

## How It Works

### 1. Image Preprocessing
- Loads input image in grayscale
- Applies binary thresholding (threshold = 128)
- Converts pixels to pure black (0) or white (255)

### 2. Share Generation
- Each pixel expands into a 2×2 pattern block
- **Black pixels**: All shares receive the same random pattern
- **White pixels**: Each share receives a different random pattern
- Uses complementary checkerboard patterns as basis matrices

### 3. Reconstruction Process
- Overlays selected shares using OR operation
- Converts 2×2 blocks back to single pixels
- Pixel becomes black if ≥2 sub-pixels in block are black

## Algorithm Details

The implementation uses a 2-out-of-2 visual cryptography scheme extended to (7,7):

```
Basis Patterns:
Pattern A: [0, 255]    Pattern B: [255, 0]
          [255, 0]              [0, 255]
```

- **Security**: Individual shares appear as random noise
- **Reconstruction**: Original image emerges when shares are combined
- **Expansion**: Output images are 2× larger in each dimension

## Example Results

The program reports reconstruction accuracy:
```
Reconstruction using shares [0, 1, 2, 3, 4, 5, 6]:
Accuracy: XX.X% (XXXX/XXXX pixels match)
```

## Configuration

Modify these parameters in `main.py`:
- `k`: Threshold number of shares needed
- `n`: Total number of shares to generate
- `input_image_path`: Path to input image
- `thresh`: Binarization threshold (default: 128)

## Applications

- **Secure Image Storage**: Distribute shares across multiple locations
- **Medical Imaging**: Protect sensitive X-ray or scan data
- **Authentication**: Visual verification systems
- **Educational**: Demonstrate cryptographic concepts

## Technical Notes

- Uses OpenCV for image processing operations
- Implements pixel expansion for visual cryptography
- Supports JPEG input/output formats
- Automatic directory creation for outputs
- Error handling for missing input files
