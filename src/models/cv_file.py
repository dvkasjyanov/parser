from pydantic import BaseModel


class CV_FileSchema(BaseModel):
    binary: bytes
