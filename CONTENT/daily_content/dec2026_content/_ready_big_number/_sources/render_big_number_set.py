#!/usr/bin/env python3
"""Big Number set 1 (Dec 2026): four feed posters in the felt-number look."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor"))
from make_big_number import poster, Figure as F

OUT = Path(__file__).resolve().parent.parent

poster(OUT / "bignumber_1_ten.jpg", "Your energy quits at", "10", "and the day isn't over.",
       "Keep going, one scoop.",
       [F("fistpump", 215, 622, 812, bottom=True),
        F("pack", 165, 40, 962, -5, bottom=True)])

poster(OUT / "bignumber_2_two.jpg", "Still need", "2", "cups before 9am?",
       "One is enough with backup.",
       [F("armscrossed", 175, 300, 858, bottom=True),
        F("skeptical", 200, 600, 858, bottom=True)])

poster(OUT / "bignumber_3_3pm.jpg", "It's", "3", "PM, and you're still going.",
       "The long afternoon, covered.",
       [F("pointing", 175, 255, 712, -4, bottom=True),
        F("pack", 175, 40, 1022, -4, bottom=True)])

poster(OUT / "bignumber_4_zero.jpg", "Skip the sugar crash.", "0", "grams of sugar per scoop.",
       "Warmth from cinnamon and ginger.",
       [F("pointing", 200, 450, 820, -10, bottom=True),
        F("pack", 165, 40, 1040, -4, bottom=True)])
print("ok")
