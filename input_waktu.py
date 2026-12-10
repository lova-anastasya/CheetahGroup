"""Read and validate countdown duration input in minutes and seconds."""


def hitung_total_detik(menit: int, detik: int) -> int:
    """Calculate total duration in seconds from minutes and seconds.

    Args:
        menit: Number of minutes (must be zero or greater).
        detik: Number of seconds (must be zero or greater).

    Returns:
        Total duration in seconds, strictly greater than zero.

    Raises:
        ValueError: If ``menit`` or ``detik`` is negative, or total is zero.

    Examples:
        >>> hitung_total_detik(1, 30)
        90
        >>> hitung_total_detik(0, 45)
        45
    """
    # Reject negative values early so invalid durations never start a timer.
    if menit < 0 or detik < 0:
        raise ValueError("Time cannot be negative.")

    total = (menit * 60) + detik

    # Require at least one second so the countdown has active steps.
    if total <= 0:
        raise ValueError("Total time must be greater than 0 seconds.")

    return total


def ambil_waktu() -> int:
    """Prompt the user for minutes and seconds until valid input is given.

    Returns:
        Validated total duration in seconds.
    """
    while True:
        try:
            menit = int(input("Masukkan jumlah menit : "))
            detik = int(input("Masukkan jumlah detik : "))
            return hitung_total_detik(menit, detik)
        except ValueError as exc:
            # Distinguish validation failures from non-integer input errors.
            if str(exc) in (
                "Time cannot be negative.",
                "Total time must be greater than 0 seconds.",
            ):
                print(f"{exc} Coba lagi.\n")
            else:
                print("Input harus berupa angka bulat!\n")
