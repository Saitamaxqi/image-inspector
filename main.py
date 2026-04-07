from inspector.cli import parse_args
from inspector.metadata import extract_metadata
from inspector.stego import extract_pgp
from inspector.utils import save_output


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

    if save_output(args.output, result):
        print(f"\nSaved to {args.output}")


if __name__ == "__main__":
    main()