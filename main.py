"""Entry point for the CheetahGroup countdown timer application.

This module coordinates time input retrieval and countdown execution in the
terminal.

How to run:
    python main.py
"""

from countdown_timer import mulai_hitung_mundur
from input_waktu import ambil_waktu


def format_countdown_header(title: str = "PENGHITUNG MUNDUR (COUNTDOWN TIMER)") -> str:
    """Format the banner header displayed when starting the timer.

    Args:
        title: Title text shown inside the header banner.

    Returns:
        Formatted header string surrounded by decorative markers.

    Examples:
        >>> format_countdown_header("TIMER")
        '=== TIMER ==='
        >>> format_countdown_header()
        '=== PENGHITUNG MUNDUR (COUNTDOWN TIMER) ==='
    """
    # Keep header formatting pure so doctests can verify output without side effects.
    return f"=== {title} ==="


def main() -> None:
    """Run the countdown timer flow from user input to countdown completion."""
    print(format_countdown_header())
    total_detik = ambil_waktu()
    mulai_hitung_mundur(total_detik)


if __name__ == "__main__":
    main()