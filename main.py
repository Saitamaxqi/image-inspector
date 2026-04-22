import os
from pathlib import Path

from inspector.cli import parse_args
from inspector.metadata import extract_metadata
from inspector.stego import extract_pgp
from inspector.utils import save_output


def generate_output_path(args):
    """Generate output path in results folder."""
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)

    if args.output:
        return results_dir / args.output

    # Generate filename based on mode and image
    mode = "metadata" if args.metadata else "stego"
    image_name = Path(args.image).stem
    return results_dir / f"{mode}_{image_name}.txt"


def main():
    args = parse_args()

    if not args.metadata and not args.steganography:
        print("Error: choose -m or -s")
        return

    if args.metadata and args.steganography:
        print("Error: choose only one mode")
        return

    if args.metadata:
        result = extract_metadata(args.image)
    else:
        result = extract_pgp(args.image)

    print(result)

    output_path = generate_output_path(args)
    if save_output(output_path, result):
        print(f"\nSaved to {output_path}")


if __name__ == "__main__":
    main()