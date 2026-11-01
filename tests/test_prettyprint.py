from utilities_perl.prettyprint import (
    data_to_json_pretty,
    print_arrays,
    print_hashes,
    set_array_item,
)


def test_print_arrays():
    out = print_arrays([["col1", "col2"], ["2col1", "2col2"]])
    assert out == "col1\tcol2\n2col1\t2col2\n"


def test_print_hashes_header_and_alignment():
    out = print_hashes([{"a": "1", "bb": "22"}, {"a": "333", "bb": "4"}])
    lines = out.splitlines()
    assert lines[0].split() == ["a", "bb"]
    assert "333" in lines[2]


def test_print_hashes_columns_first():
    out = print_hashes([{"a": "1", "z": "2"}], {"columns": ["z"]})
    header = out.splitlines()[0].split()
    assert header[0] == "z"


def test_set_array_item():
    array = ["a", "b", ["c", "d"]]
    set_array_item(array, 1, "e")
    assert array == ["a", "e", ["c", "d"]]


def test_json_easy():
    out = data_to_json_pretty({"a": "b"}, {"order": ["b"], "indent_text": " "})
    assert out == '{\n "a": "b"\n}'


def test_json_reorder():
    out = data_to_json_pretty(
        {"a": "b", "c": "d"}, {"order": ["c"], "indent_text": " "}
    )
    assert out == '{\n "c": "d",\n "a": "b"\n}'


def test_json_nested_hash():
    out = data_to_json_pretty(
        {"a": {"e": "f"}, "c": "d"}, {"order": ["c"], "indent_text": " "}
    )
    assert out == '{\n "c": "d",\n "a": {\n  "e": "f"\n }\n}'


def test_json_array():
    out = data_to_json_pretty(
        {"a": ["e", "f"], "c": "d"}, {"order": ["c"], "indent_text": " "}
    )
    assert out == '{\n "c": "d",\n "a": [\n  "e",\n  "f"\n ]\n}'
