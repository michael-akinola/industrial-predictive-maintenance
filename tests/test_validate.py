import pytest

from pdm.validate import validate

HEADER = "Horizontal_vibration_signals,Vertical_vibration_signals\n"


def test_complete_recording(tmp_path):
    path = tmp_path / "1.csv"
    path.write_text(HEADER + "0.1,-0.2\n" * 32768)
    assert validate(path) == 32768


@pytest.mark.parametrize(
    "content, message",
    [
        ("Vertical,Horizontal\n", "headers"),
        (HEADER + "1,2\n", "found 1"),
        (HEADER + "1,NaN", "line 2"),
        (HEADER + "missing,2", "line 2"),
        (HEADER + "1,2,3", "line 2"),
    ],
)
def test_invalid_recording(tmp_path, content, message):
    path = tmp_path / "1.csv"
    path.write_text(content)
    with pytest.raises(ValueError, match=message):
        validate(path)
