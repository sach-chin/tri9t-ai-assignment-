from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile


class FileStorage:

    BASE_DIR = Path("storage/pdfs")

    @classmethod
    def save_pdf(cls, file: UploadFile) -> str:
        """
        Save uploaded PDF to storage/pdfs/

        Returns:
            Absolute path of saved PDF
        """

        cls.BASE_DIR.mkdir(parents=True, exist_ok=True)

        filename = f"{uuid4()}_{file.filename}"

        file_path = cls.BASE_DIR / filename

        with open(file_path, "wb") as buffer:
            buffer.write(file.file.read())

        return str(file_path)