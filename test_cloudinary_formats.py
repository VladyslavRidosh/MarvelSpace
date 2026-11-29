
import zipfile
import cloudinary
import cloudinary.uploader

cloudinary.config(secure=True)

archive = zipfile.ZipFile("marvelspace_media.zip")

formats = [".ico", ".jfif", ".mp4"]

for extension in formats:
    item = next(
        (
            file for file in archive.infolist()
            if file.filename.lower().endswith(extension)
        ),
        None,
    )

    if item is None:
        print(f"NOT FOUND: {extension}")
        continue

    resource_type = "video" if extension == ".mp4" else "image"
    public_id = f"cloudinary_test/format_check_{extension[1:]}"

    try:
        with archive.open(item) as file:
            content = file.read()

        result = cloudinary.uploader.upload(
            content,
            public_id=public_id,
            resource_type=resource_type,
            overwrite=True,
        )

        print(f"SUCCESS: {extension}")
        print("Detected format:", result.get("format"))

        cloudinary.uploader.destroy(
            result["public_id"],
            resource_type=resource_type,
        )

    except Exception as error:
        print(f"FAILED: {extension}")
        print(error)

archive.close()
