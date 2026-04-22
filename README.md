# Image Inspector

A Python tool for analyzing image files to extract EXIF metadata and detect hidden PGP data embedded within images.

## Features

- **Metadata Extraction**: Extract EXIF metadata including:
  - Camera information (make, model, lens)
  - Date and time stamps
  - GPS coordinates (latitude and longitude)
  - Image dimensions and resolution
  - Software used to create/edit the image
- **Steganography Detection**: Scan images for hidden PGP data

## Prerequisites

- Python 3.8 or higher
- Pillow library for image processing

## Setup

1. Clone or navigate to the project directory:
   ```bash
   cd image-inspector
   ```

2. Install the required dependency:
   ```bash
   pip install Pillow
   ```

## Usage

### Basic Usage

```bash
python3 main.py -m samples/test_meta_data.jpg
```

This extracts metadata and automatically saves results to `results/` folder.

### Command Line Options

| Flag | Description |
|------|-------------|
| `-m, --metadata` | Extract metadata from the image |
| `-s, --steganography` | Detect hidden PGP data inside the image |
| `-o, --output` | (Optional) Custom output filename in results folder |
| `image` | Path to image file |

### Examples

**Extract metadata (auto-save to results):**
```bash
python3 main.py -m samples/test_meta_data.jpg
```
Output saved to: `results/metadata_samples_test_meta_data.jpg.txt`

**Extract with custom filename:**
```bash
python3 main.py -m samples/test_meta_data.jpg -o my_report.txt
```
Output saved to: `results/my_report.txt`

**Detect PGP data:**
```bash
python3 main.py -s samples/suspicious.png
```

## Output Format

Results are always saved to the `results/` directory. The tool generates descriptive filenames based on:
- Analysis mode (metadata/steganography)
- Source image name
- Or your custom filename (if provided with `-o`)

## Ethical Use Guidelines

This tool is designed for legitimate security research, forensic analysis, and educational purposes. **You must adhere to the following ethical guidelines:**

### Permitted Uses
- Analyzing images you own or created
- Security research on systems you are authorized to test
- Educational purposes in controlled environments
- Digital forensics with proper authorization
- Incident response and malware analysis

### Prohibited Uses
- Analyzing images without explicit permission from the owner
- Gathering location data from photos without consent
- Violating privacy laws or regulations (GDPR, CCPA, etc.)
- Stalking, harassment, or any form of unauthorized surveillance
- Extracting data from images shared with an expectation of privacy

## Legal Warnings

**Important: Unauthorized image analysis may violate laws in your jurisdiction.**

- **Privacy Laws**: Extracting metadata (especially GPS coordinates) from images without permission may violate privacy protection laws.
- **Computer Fraud Laws**: In many jurisdictions, accessing or analyzing data without authorization is illegal.
- **Data Protection**: GDPR, CCPA, and similar regulations may apply when processing personal data extracted from images.
- **Consent Required**: Always obtain explicit written consent before analyzing images you do not own.

**The authors of this tool assume no liability for misuse or damage caused by this software.**

## Configuration

No additional configuration is required. The tool automatically:
- Creates the `results/` directory if it doesn't exist
- Generates descriptive output filenames
- Handles various image formats (JPEG, PNG, TIFF, etc.)

## Troubleshooting

**Error: "choose -m or -s"**
- You must specify either metadata (`-m`) or steganography (`-s`) mode

**Error: "choose only one mode"**
- Cannot use both `-m` and `-s` flags simultaneously

**No GPS coordinates shown**
- The image may not contain GPS data
- GPS data is often stripped by social media platforms

## License

This tool is provided as-is for educational and authorized security research purposes only.
