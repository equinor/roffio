from io import BytesIO, StringIO

import pytest

import roffio
from _roffio.endianness_handler import RoffFormatError
from _roffio.exceptions import RoffWriteError
from _roffio.parser import ParsingException, RoffSyntaxError, RoffTypeError
from _roffio.tokenizer.errors import TokenizationError, WrongFileModeError


@pytest.mark.parametrize(
    "error",
    [
        ParsingException,
        RoffFormatError,
        RoffSyntaxError,
        RoffTypeError,
        RoffWriteError,
        TokenizationError,
        WrongFileModeError,
    ],
)
def test_public_error_is_the_original_class(error):
    assert error.__name__ in roffio.__all__
    assert getattr(roffio, error.__name__) is error


@pytest.mark.parametrize(
    ("text", "error"),
    [
        ("not a ROFF file", TokenizationError),
        ("roff-asc tag filedata endtag", RoffFormatError),
        ("roff-asc tag a int n 1", RoffSyntaxError),
        ("roff-asc tag a bool flag - endtag", RoffSyntaxError),
        ('roff-asc tag a bool flag "1" endtag', RoffTypeError),
        ("roff-asc tag a bool flag 2 endtag", RoffTypeError),
        ("roff-asc tag a int n 999999999999999999999 endtag", RoffTypeError),
    ],
)
def test_read_errors(text, error):
    with pytest.raises(error):
        roffio.read(StringIO(text))


def test_lazy_read_wrong_file_mode():
    with (
        roffio.lazy_read(BytesIO(b"roff-asc")) as tags,
        pytest.raises(roffio.WrongFileModeError),
    ):
        next(tags)


def test_write_invalid_binary_string():
    with pytest.raises(roffio.RoffWriteError):
        roffio.write(BytesIO(), {"a": {"name": "contains\0null"}})
