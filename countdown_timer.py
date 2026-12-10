"""Format and run countdown timer display in the terminal."""

import time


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


def mulai_hitung_mundur(total_detik: int) -> None:
    """Display a second-by-second countdown until time runs out.

    Args:
        total_detik: Total countdown duration in seconds.

    Raises:
        ValueError: If ``total_detik`` is negative.
    """
    if total_detik < 0:
        raise ValueError("Duration cannot be negative.")

    print("\nTimer dimulai...")
    while total_detik > 0:
        print(f"\rSisa waktu: {format_waktu(total_detik)}", end="", flush=True)
        time.sleep(1)
        total_detik -= 1

    print("\rSisa waktu: 00:00")
    print("\nWaktu Habis!")
