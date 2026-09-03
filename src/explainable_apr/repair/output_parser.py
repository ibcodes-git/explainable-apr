import re


def clean_repaired_code(response: str) -> str:
    """Remove common formatting artifacts from generated repair code."""

    if not isinstance(response, str):
        raise TypeError("response must be a string")

    cleaned = response.strip()

    fenced_match = re.fullmatch(
        r"```(?:python)?\s*\n?(.*?)\n?```",
        cleaned,
        flags=re.DOTALL | re.IGNORECASE,
    )

    if fenced_match:
        cleaned = fenced_match.group(1).strip()

    return cleaned