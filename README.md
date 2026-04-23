# Image Inspector

A command-line tool for analyzing image files to extract EXIF metadata (including GPS coordinates) and detect hidden PGP data embedded within images.

---

## Prerequisites

- Python **3.8** or higher
- [Pillow](https://pypi.org/project/Pillow/) — Python Imaging Library

---

## Setup

1. Navigate to the project directory:
   ```bash
   cd image-inspector
   ```

2. Install the required dependency:
   ```bash
   pip install Pillow
   ```

---

## Configuration

No additional configuration is required. The `results/` directory is created automatically when saving output with `-o`.

---

## Usage

### Syntax

```bash
python3 main.py [-m] [-s] [-c] [-o OUTPUT] <image>
```

### Command Line Options

| Flag | Description |
|------|-------------|
| `-m, --metadata` | Extract EXIF metadata from the image |
| `-s, --steganography` | Detect hidden PGP data inside the image |
| `-c, --combined` | Run both metadata extraction and PGP detection |
| `-o, --output` | (Optional) Save results to this filename inside `results/` folder |
| `image` | Path to the image file to analyze |

> **Note:** You must specify exactly one of `-m`, `-s`, or `-c`.  
> If `-o` is omitted, results are printed to the terminal only.

### Examples

**Extract metadata (terminal output only):**
```bash
python3 main.py -m samples/photo.jpg
```

**Extract metadata and save to file:**
```bash
python3 main.py -m samples/photo.jpg -o report.txt
```
Output saved to: `results/report.txt`

**Detect hidden PGP data:**
```bash
python3 main.py -s samples/suspicious.png
```

**Run both analyses at once:**
```bash
python3 main.py -c samples/photo.jpg -o full_report.txt
```

---

## Output

Extracted metadata includes:

- Camera make, model, and lens information
- Date and time stamps
- GPS coordinates (latitude and longitude) — when available
- Image dimensions, resolution, and orientation
- Software used to create or edit the image

GPS coordinates are displayed in degrees°minutes'seconds" format (e.g., `50.0°49.0'8.59"N`).

---

## Troubleshooting

**`Error: choose -m, -s, or -c`**  
You must specify a mode flag when running the tool.

**`No hidden PGP key found.`**  
The image does not contain an embedded PGP key block.

**No GPS coordinates shown**  
The image does not have GPS EXIF data, or it was stripped (common with images uploaded to social media).

---

## ⚠️ Ethical Use Guidelines

This tool is intended **solely** for legitimate security research, digital forensics, and educational purposes.

### Permitted Uses
- Analyzing images you own or have created
- Authorized penetration testing and security research
- Academic and educational use in controlled environments
- Incident response and forensic investigations with proper authorization

### Prohibited Uses
- Analyzing images without the explicit permission of the owner
- Extracting GPS location data from photos without the subject's consent
- Stalking, surveillance, or any form of harassment
- Any use that violates privacy laws or regulations (e.g., GDPR, CCPA)
- Extracting personal data from images shared with an expectation of privacy

---

## ⚖️ Legal Warnings

> **Unauthorized image analysis may be illegal in your jurisdiction.**

- **Privacy Laws:** Extracting personal metadata — especially GPS coordinates — from images without consent may violate privacy protection laws.
- **Computer Fraud Laws:** Unauthorized access to or analysis of data may constitute a criminal offence under laws such as the Computer Fraud and Abuse Act (CFAA) or equivalent legislation.
- **Data Protection Regulations:** GDPR, CCPA, and similar laws may apply when processing personal data embedded in images.
- **Consent is Required:** Always obtain explicit, written permission before analyzing images that you do not own.

**The authors of this tool bear no liability for any misuse, damage, or legal consequences arising from its use.**

---

## License

This tool is provided as-is for educational and authorized security research purposes only.
