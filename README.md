## Orbital Calculations

**Goal:** Finding orbital sections where satellite velocity is orthogonal to the orbital velocity of the Earth.
Orbit is specified by the shell's inclination (J) and RAAN of an orbital plane (G). Date is required. Vernal Equinox is assumed on 20 March. Length of a year is assumed 365.25 days. Ecliptic and satellite orbit's vectors are transformed into Earth-Centered-Inertial (ECI) frame of reference right-axes-North.

Dot-product of the velocities is graphed, and subzero sections are highlighted (see the figure attached). The orbital sections are output as angular ranges φ counted in equatorial plane easterly from Vernal Equinox line connecting the Earth and the Sun.

The code is tested on [Starlink orbital parameters](https://en.wikipedia.org/w/index.php?oldid=1319964705#First_generation).
