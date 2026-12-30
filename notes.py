import hashlib
from pathlib import Path


TARGET_HASH = (
    "88ec1f7738875fc4386211e7a29fd9ff"
    "660f2d53dabdf5a2e98939ef9b8db1fd"
)


def calculate_hash(value):
    return hashlib.sha256(value.encode()).hexdigest()


def find_matching_entry(filename):
    dictionary_path = Path(__file__).parent / filename

    if not dictionary_path.exists():
        print("Required file not found.")
        return None

    with dictionary_path.open("r", encoding="utf-8") as file:
        entries = [line.strip() for line in file if line.strip()]

    for entry in entries:
        if calculate_hash(entry) == TARGET_HASH:
            return entry

    return None


def derive_key(seed):
    material = "RobinVault::" + seed
    return hashlib.sha256(material.encode()).hexdigest()


if __name__ == "__main__":
    print("Checking archived notes...")
    result = find_matching_entry("dictionary.txt")

    if result:
        print("Matching entry found.")
        print("Derived key:")
        print(derive_key(result))
    else:
        print("No matching entry found.")


# Possible passwords are some like 5gy6, 8k2m, 3p7x, etc.
# They follow the same format as the entries in dictionary.txt.
