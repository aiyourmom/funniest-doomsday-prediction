import os

# Candidates scored against the judge criteria, most important first:
# A (Pi Day, pi digit computed, mathematicians switch it off): K1 pass, K2 good,
#    K3 perfect (Pi Day IS pi) but the "last digit of pi" joke is a known one.
# B (CHOSEN, leap day collects four years of owed sleep): K1 pass, K2 strongest
#    (surprising debt-collector image, 8 billion lying down at once), K3 perfect
#    (leap day IS the four-year debt), K4 freshest premise, K5 tight one line.
# C (Christmas, Santa cancels it when the naughty list hits 8 billion): K1 pass,
#    K2 funny but the Santa angle is the most common of the three, K3 obvious.
# B wins on K2 first, then K3/K4. Feb 29, 2028 is a real leap day.

TEXT = "February 29, 2028: the world ends when leap day finally collects the four years of sleep it is owed, and all 8 billion of us lie down at once."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
