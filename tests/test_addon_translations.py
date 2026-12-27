from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
ADDON_DIR = ROOT_DIR / "addon" / "ha-95598"


def option_names() -> set[str]:
    names = set()
    in_options = False
    for line in (ADDON_DIR / "config.yaml").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        if indent == 0:
            in_options = line.strip() == "options:"
        elif in_options and indent == 2:
            names.add(line.strip().split(":", 1)[0])
    return names


def translation_fields(path: Path) -> dict[str, set[str]]:
    entries = {}
    current_option = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        if indent == 2:
            current_option = line.strip().split(":", 1)[0]
            entries[current_option] = set()
        elif indent == 4 and current_option is not None:
            entries[current_option].add(line.strip().split(":", 1)[0])
    return entries


def test_translations_explain_every_addon_option():
    expected_options = option_names()
    assert expected_options

    for language in ("zh-Hans", "en"):
        entries = translation_fields(ADDON_DIR / "translations" / f"{language}.yaml")
        assert entries.keys() == expected_options, language
        for option, fields in entries.items():
            assert {"name", "description"} <= fields, f"{language}: {option}"
