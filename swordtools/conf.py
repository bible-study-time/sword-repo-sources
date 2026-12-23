"""SWORD .conf files."""


def render_conf(module_name, fields):
    """fields: list of (key, value) pairs, in order; a key may repeat
    (Feature, History_x.y). A value's newlines become SWORD's \\par, since a
    conf value is one line."""
    lines = [f"[{module_name}]"]
    for key, value in fields:
        value = str(value).strip().replace("\r\n", "\n").replace("\n\n", "\\par\\par ").replace("\n", "\\par ")
        lines.append(f"{key}={value}")
    return ("\n".join(lines) + "\n").encode("utf-8")
