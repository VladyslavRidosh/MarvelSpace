
import os
import cloudinary
import cloudinary.uploader
import cloudinary.api

from django.core.files.storage import Storage
from django.core.exceptions import ImproperlyConfigured
from django.utils.deconstruct import deconstructible


@deconstructible
class CloudinaryMediaStorage(Storage):

    def __init__(self):
        if not os.environ.get("CLOUDINARY_URL"):
            raise ImproperlyConfigured(
                "CLOUDINARY_URL environment variable is not configured."
            )

        cloudinary.config(secure=True)

    def _resource_type(self, name):
        extension = os.path.splitext(name)[1].lower()

        if extension in [".mp4", ".mov", ".avi", ".webm"]:
            return "video"

        return "image"

    def _public_id(self, name):
        name = name.replace("\\", "/").lstrip("/")
        return os.path.splitext(name)[0]

    def _save(self, name, content):
        resource_type = self._resource_type(name)

        result = cloudinary.uploader.upload(
            content,
            public_id=self._public_id(name),
            resource_type=resource_type,
            overwrite=True,
            use_filename=False,
            unique_filename=False,
        )

        return name.replace("\\", "/")

    def delete(self, name):
        if not name:
            return

        cloudinary.uploader.destroy(
            self._public_id(name),
            resource_type=self._resource_type(name),
        )

    def exists(self, name):
        if not name:
            return False

        try:
            cloudinary.api.resource(
                self._public_id(name),
                resource_type=self._resource_type(name),
            )
            return True
        except Exception:
            return False

    
    
    def url(self, name):
        if not name:
            return ""

        resource_type = self._resource_type(name)
        public_id = self._public_id(name)
        extension = os.path.splitext(name)[1].lstrip(".")

        if extension.lower() == "jfif":
            extension = "jpg"

        result = cloudinary.utils.cloudinary_url(
            public_id,
            resource_type=resource_type,
            secure=True,
            format=extension,
        )

        return result[0]


    def size(self, name):
        resource = cloudinary.api.resource(
            self._public_id(name),
            resource_type=self._resource_type(name),
        )
        return resource.get("bytes", 0)
