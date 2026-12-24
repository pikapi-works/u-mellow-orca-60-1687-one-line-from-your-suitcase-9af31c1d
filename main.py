"""One line from your suitcase right after the trip.

The brief wants the suitcase's own voice, short, specific and
instantly recognisable, so the line is built from the two abuses
every suitcase actually suffers: being sat on to force it shut,
and then being abandoned unopened by the door for over a week.
Lisbon is the named place that makes the memory specific instead
of generic travel, and nine days is the repeated count that turns
forgetfulness into a grievance with a tally kept. Both details
come before the punchline, the way the recent winners stack
evidence first and only then let the speaker incriminate itself.
The magnets are the petty prize: the cheapest souvenirs, the ones
nobody asked it to carry, now claimed as compensation. That claim
is the revenge symmetry, small property seized for services
rendered, and it sits in the back half where the brief wants it.
The final two words are the hammer. Unpack yourself is a worker
quitting mid-shift, funnier than any complaint about wheels or
airport floors because it refuses the one job left to do.
Rejected alternatives: the fifth snow globe, which mocks the
owner's taste but gives the suitcase no grievance of its own;
three countries on three wheels, a good image without the
abandonment count; and warm versions about boarding passes and
sand, which are tender where the winning lines are petty. I also
rejected naming the owner, because the door and the nine days
already identify exactly whose hallway this is.
The gate is 160 characters and the line uses 115, leaving room
the joke does not need, one line with no explanation after it.
Determinism is kept by hard-coding the sentence as one literal,
writing it once with a single trailing newline, and using no
random choice, clock, network, or environment input in the file.
Revision audit: the spare characters were checked against adding
the broken wheel or the weight of the bottles, and both were
rejected. A wheel is travel damage, suffered once; nine days by
the door is neglect, suffered daily, and neglect is what earns
the magnets. The two final words must stay last and unsoftened,
because a suitcase that explains itself is still doing its job,
and this one has formally stopped.
The same bytes come out on every run, on any machine, forever.
Re-reading it cold, nine days rather than a week is what keeps the tally sounding kept by the suitcase itself, not estimated by the owner.
"""

import os

# Sat on in Lisbon, ignored nine days: the magnets are severance.
TEXT = "You sat on me to close me in Lisbon, then left me by the door nine days. The magnets are mine now. Unpack yourself."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")
