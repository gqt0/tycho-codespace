"""Check that Python and wndsn-tycho are ready and that Tycho answers: one request."""

import sys

version = sys.version.split()[0]
if sys.version_info < (3, 10):
    sys.exit(f"Python {version} is too old: the mini-courses need Python 3.10 or later.")

try:
    from wndsn_tycho import Tycho, TychoHTTPError
except ImportError:
    sys.exit("The package wndsn-tycho is missing. Install it with:  pip install wndsn-tycho")

try:
    mast = Tycho().range(size=4.5, alpha=2)
except TychoHTTPError as error:
    sys.exit(f"Tycho could not be reached: {error}")

print(f"Python {version} and wndsn-tycho are ready.")
print(f"Tycho answers: a mast of 4.5 m that appears at 2° is {mast.distance:.2f} m away.")
