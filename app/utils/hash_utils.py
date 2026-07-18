import hashlib


class HashUtils:

    @staticmethod
    def sha256_file(file_path: str) -> str:
        sha256 = hashlib.sha256()

        with open(file_path, "rb") as f:
            while chunk := f.read(8192):
                sha256.update(chunk)

        return sha256.hexdigest()
    @staticmethod
    def sha256_text(text: str) -> str:

        import hashlib

        return hashlib.sha256(
            text.encode("utf-8")
        ).hexdigest()