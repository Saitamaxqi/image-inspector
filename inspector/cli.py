import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        prog="image-inspector",
        description="Analyze images for metadata and hidden PGP data."
    )

    parser.add_argument(
        "-m", "--metadata",
        action="store_true",
        help="Extract metadata from the image"
    )

    parser.add_argument(
        "-s", "--steganography",
        action="store_true",
        help="Detect hidden PGP data inside the image"
    )

    parser.add_argument(
        "-c", "--combined",
        action="store_true",
        help="Run both metadata extraction and PGP detection"
    )

    parser.add_argument(
        "-o", "--output",
        required=False,
        help="(Optional) Custom output filename in results folder"
    )

    parser.add_argument(
        "image",
        help="Path to image file"
    )

    return parser.parse_args()