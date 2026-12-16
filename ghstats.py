"""Door openings from guests' phones at Schöndorf Hostel, by local hour.

Source: access log of the guest API, successful unlocks only,
17 Nov - 15 Dec 2026 (29 full days). Shared by all page generators.
"""
OPENINGS = [73, 45, 20, 16, 16, 14, 48, 86, 125, 174, 60, 55,
            78, 38, 54, 173, 125, 142, 108, 147, 181, 191, 172, 133]
TOTAL = sum(OPENINGS)
NIGHT = [h for h in range(24) if h >= 20 or h < 8]
SHARE = round(100 * sum(OPENINGS[h] for h in NIGHT) / TOTAL)
ORDER = [*range(8, 24), *range(0, 8)]          # day first, so the night is one block


def total(sk):
    return f'{TOTAL:,}'.replace(',', ' ' if sk else ',')


def share(sk):
    return f'{SHARE} %' if sk else f'{SHARE}%'


def bars(sk, labels=True):
    """24 columns. Styling lives in each design's own stylesheet (.hrs)."""
    top = max(OPENINGS)
    cols = ''.join(
        f'<i{" class=n" if h in NIGHT else ""} style="--v:{OPENINGS[h] / top:.3f}" '
        f'data-t="{h}:00 – {(h + 1) % 24}:00 · {OPENINGS[h]}"></i>' for h in ORDER)
    axis = ''.join(f'<span>{h}:00</span>' for h in (8, 12, 16, 20, 0, 4)) if labels else ''
    text = (f'Stĺpcový graf otvorení dverí z mobilu podľa hodiny. {SHARE} % z {total(sk)} otvorení pripadá na čas od 20:00 do 8:00, najviac medzi 21:00 a 22:00.'
            if sk else
            f'Column chart of doors opened from a phone, by hour. {SHARE}% of {total(sk)} openings fall between 20:00 and 8:00, with the peak from 21:00 to 22:00.')
    return (f'<div class="hrs" role="img" aria-label="{text}"><div class="cols">{cols}</div>'
            + (f'<div class="ax">{axis}</div>' if labels else '') + '</div>')
