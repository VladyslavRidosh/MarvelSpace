
import os
import zipfile
from pathlib import Path

import cloudinary
import cloudinary.uploader


ARCHIVE = Path("marvelspace_media.zip")


def get_resource_type(filename):
    extension = Path(filename).suffix.lower()

    if extension in {".mp4", ".mov", ".avi", ".webm"}:
        return "video"

    return "image"


def main():
    if not os.environ.get("CLOUDINARY_URL"):
        raise RuntimeError("CLOUDINARY_URL is not configured.")

    if not ARCHIVE.exists():
        raise FileNotFoundError(f"Archive not found: {ARCHIVE}")

    cloudinary.config(secure=True)

    with zipfile.ZipFile(ARCHIVE, "r") as archive:
        files = [
            item for item in archive.infolist()
            if not item.is_dir()
        ]

        successful = 0
        failed = []

        print(f"Files to upload: {len(files)}")

        for index, item in enumerate(files, start=1):
            name = item.filename.replace("\\", "/").lstrip("/")

            if ".." in Path(name).parts:
                failed.append((name, "Unsafe archive path"))
                continue

            resource_type = get_resource_type(name)
            public_id = str(Path(name).with_suffix("")).replace("\\", "/")

            try:
                with archive.open(item) as file:
                    result = cloudinary.uploader.upload(
                        file,
                        public_id=public_id,
                        resource_type=resource_type,
                        overwrite=True,
                        use_filename=False,
                        unique_filename=False,
                    )

                successful += 1

                print(
                    f"[{index}/{len(files)}] OK: {name} "
                    f"({result.get('resource_type')})"
                )

            except Exception as error:
                failed.append((name, str(error)))
                print(f"[{index}/{len(files)}] FAILED: {name}")

        print("\n========== SUMMARY ==========")
        print(f"Successful: {successful}")
        print(f"Failed: {len(failed)}")

        if failed:
            print("\nFailed files:")
            for name, error in failed:
                print(f"- {name}: {error}")


if __name__ == "__main__":
    main()
