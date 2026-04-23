import os
from pathlib import Path

from inspector.cli import parse_args
from inspector.metadata import extract_metadata
from inspector.stego import extract_pgp
from inspector.utils import save_output


def generate_output_path(output_filename):
    """Generate output path in results folder."""
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)
    return results_dir / output_filename


def main():
    args = parse_args()

    if not args.metadata and not args.steganography and not args.combined:
        print("Error: choose -m, -s, or -c")
        return

    if args.combined:
        metadata_result = extract_metadata(args.image)
        pgp_result = extract_pgp(args.image)
        result = f"=== Metadata ===\n{metadata_result}\n\n=== Steganography ===\n{pgp_result}"
    elif args.metadata:
        result = extract_metadata(args.image)
    else:
        result = extract_pgp(args.image)

    print(result)

    if args.output:
        output_path = generate_output_path(args.output)
        if save_output(output_path, result):
            print(f"\nSaved to {output_path}")


if __name__ == "__main__":
    main()