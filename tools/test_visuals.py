from xml.etree import ElementTree

from tools.gen_visuals import outputs


def test_diagrams_are_in_sync():
    files = dict(outputs())
    assert len(files) >= 12
    for path, expected in files.items():
        assert path.read_text() == expected, "python tools/gen_visuals.py"
        if path.suffix == ".svg":
            assert len(ElementTree.fromstring(expected).findall("{*}g")) >= 3
