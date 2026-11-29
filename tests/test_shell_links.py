"""The shell hands an outside address, or a local archive app's own (zotero:, calibre:), to the system when the person clicked it
(shell/main.cpp navigate handler; the wiki's assets/offsite.js asks first and only then lets the link through)."""
from pathlib import Path

SHELL = Path(__file__).resolve().parents[1] / "shell" / "main.cpp"


def test_a_clicked_outside_or_app_address_goes_to_the_system_never_the_window():
    text = SHELL.read_text(encoding="utf-8")
    handler = text[text.index("event::navigate"):text.index("event::title")]
    assert "user_initiated()" in handler and "open_external(target)" in handler
    for scheme in ("https", "http", "zotero", "calibre"):
        assert f'scheme == "{scheme}"' in handler
    assert handler.rindex("policy::block") > handler.index("open_external")      # the window itself never moves to it
