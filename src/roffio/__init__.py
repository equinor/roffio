import roffio.version
from _roffio.endianness_handler import RoffFormatError
from _roffio.exceptions import RoffWriteError
from _roffio.parser import ParsingException, RoffSyntaxError, RoffTypeError
from _roffio.reading import lazy_read, read
from _roffio.tokenizer.errors import TokenizationError, WrongFileModeError
from _roffio.writing import Format, write

__author__ = """Equinor"""
__email__ = "fg_sib-scout@equinor.com"

__version__ = roffio.version.version

__all__ = [
    "Format",
    "ParsingException",
    "RoffFormatError",
    "RoffSyntaxError",
    "RoffTypeError",
    "RoffWriteError",
    "TokenizationError",
    "WrongFileModeError",
    "lazy_read",
    "read",
    "write",
]
