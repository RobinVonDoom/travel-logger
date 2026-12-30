from pathlib import Path
from zipfile import ZipFile


def inspect_archive(archive_path):
    archive = Path(archive_path)

    if not archive.exists():
        print(f"Archive not found: {archive}")
        return

    if not archive.is_file():
        print("The supplied path is not a file.")
        return

    try:
        with ZipFile(archive, "r") as zip_file:
            files = zip_file.namelist()

            print(f"\nArchive: {archive.name}")
            print(f"Total entries: {len(files)}")
            print("-" * 40)

            for filename in files:
                print(filename)

    except Exception as error:
        print(f"Unable to read archive: {error}")


if __name__ == "__main__":
    archive_name = input("Archive path: ").strip()
    inspect_archive(archive_name)
