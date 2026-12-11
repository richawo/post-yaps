from enum import StrEnum

class PostMediaBodyMime(StrEnum):
    IMAGEJPEG = "image/jpeg"
    IMAGEPNG = "image/png"
    IMAGEWEBP = "image/webp"
    VIDEOMP4 = "video/mp4"

    def __str__(self) -> str:
        return str(self.value)
