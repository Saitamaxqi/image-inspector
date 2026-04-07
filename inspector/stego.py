def extract_pgp(image_path):
    try:
        with open(image_path, "rb") as f:
            data = f.read()

        text = data.decode("utf-8", errors="ignore")

        start = "-----BEGIN PGP PUBLIC KEY BLOCK-----"
        end = "-----END PGP PUBLIC KEY BLOCK-----"

        start_idx = text.find(start)
        end_idx = text.find(end)

        if start_idx == -1 or end_idx == -1:
            return "No hidden PGP key found."

        end_idx += len(end)
        return text[start_idx:end_idx]

    except Exception as e:
        return f"Error detecting hidden data: {e}"