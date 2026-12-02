#! /usr/bin/env python3

""" joinclipboard.py """

import sys
import pyperclip
from titlecase import titlecase
import re

# -------------------------------------------------------------------
def main():
    """ Main function. """
    clipboard = False
    argv = sys.argv[1:]

    if not argv or argv[0] == '':
        # try clipboard
        inputtext = pyperclip.paste()
        if inputtext != "".strip():
            clipboard = True
        else:
            # no arguments, no clipboard text
            sys.exit(1)
    else:
        inputtext = ' '.join(argv)
        inputtext = inputtext.strip()
        
    outputtext = re.sub(r"\s+", " ", inputtext)
    outputtext = re.sub(r" +", " ", outputtext)
    outputtext = outputtext.strip()

    if clipboard:
        pyperclip.copy(outputtext)

    print(outputtext, file=sys.stdout)


# ------------------------------------------------------------
if __name__ == '__main__':
    main()
