import locale
import time

locale.setlocale(locale.LC_TIME, "C")
seconds = time.time()
date = time.strftime("%b %d %Y", time.localtime(seconds))

print(
    f"Seconds since January 1, 1970: {seconds:,.4f} or "
    f"{seconds:.2e} in scientific notation"
    )
print(date)
