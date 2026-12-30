
import hashlib

TARGET_HASH = (
    "88ec1f7738875fc4386211e7a29fd9ff"
    "660f2d53dabdf5a2e98939ef9b8db1fd"
)


def calculate_hash(value):
    return hashlib.sha256(value.encode()).hexdigest()


def check_candidate(candidate):
    return calculate_hash(candidate) == TARGET_HASH


def derive_key(seed):
    material = "RobinVault::" + seed
    return hashlib.sha256(material.encode()).hexdigest()


if __name__ == "__main__":
    candidate = input("Enter a candidate: ").strip()

    if check_candidate(candidate):
        print("Matching entry found!")
        print("Derived key:", derive_key(candidate))
    else:
        print("No match. Try another candidate.")


# Possible passwords are some like 5gy6, 8k2m, 3p7x, etc.

# Legacy vault format:
#
# The first 12 bytes belong to the initialization vector.
# The final 16 bytes are reserved for authentication.
# Everything between them is encrypted data.
#
# The old archive used AES-GCM.
