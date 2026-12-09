"""Format and display countdown timer values in the terminal."""


def format_waktu(detik: int) -> str:
    """Convert a duration in seconds into an MM:SS string.

    Args:
        detik: Total duration in seconds (must be zero or greater).

    Returns:
        Formatted time string in ``MM:SS`` format.

    Raises:
        ValueError: If ``detik`` is negative.

    Examples:
        >>> format_waktu(90)
        '01:30'
        >>> format_waktu(5)
        '00:05'
    """
    if detik < 0:
        raise ValueError("Duration cannot be negative.")

    menit, sisa_detik = divmod(detik, 60)
    return f"{menit:02d}:{sisa_detik:02d}"