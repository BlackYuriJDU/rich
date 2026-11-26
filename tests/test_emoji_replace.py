from rich._emoji_replace import _emoji_replace


def test_a_colon_free_string_is_returned_without_substitution() -> None:
    calls = []

    def sub(repl, text):
        calls.append(text)
        return text

    assert (
        _emoji_replace("no emoji codes here", _emoji_sub=sub) == "no emoji codes here"
    )
    assert calls == []


def test_a_string_with_a_colon_still_runs_the_substitution() -> None:
    calls = []

    def sub(repl, text):
        calls.append(text)
        return text

    assert _emoji_replace(":smile:", _emoji_sub=sub) == ":smile:"
    assert calls == [":smile:"]


def test_an_emoji_code_is_still_replaced() -> None:
    assert _emoji_replace(":smile:") != ":smile:"
