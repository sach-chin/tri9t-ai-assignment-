from app.utils.hash_utils import HashUtils

hash_value = HashUtils.sha256_file(
    "documents/ct200_manual.pdf"
)

print(hash_value)