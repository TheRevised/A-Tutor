import re


def normalize_whitespace(text: str) -> str:
    normalized_lines = [" ".join(line.split()) for line in text.replace("\r\n", "\n").split("\n")]
    normalized_text = "\n".join(normalized_lines)
    normalized_text = re.sub(r"\n{3,}", "\n\n", normalized_text)
    return normalized_text.strip()


def strip_control_chars(text: str) -> str:
    return "".join(ch for ch in text if ch == "\n" or ch == "\t" or ord(ch) >= 32)


def truncate_text(text: str, max_len: int) -> str:
    if max_len <= 0:
        return ""
    if len(text) <= max_len:
        return text
    return text[:max_len].rstrip()


def sanitize_for_prompt(text: str, max_len: int = 3000) -> str:
    no_control = strip_control_chars(text or "")
    normalized = normalize_whitespace(no_control)
    return truncate_text(normalized, max_len=max_len)
