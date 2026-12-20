Counting classes in Nadler's profile problem by depth: An extension of Zixuan He's separation theorem
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex, or run pdflatex note.tex
twice. The bibliography is included in note.tex.

Run python3 check.py with Python 3.9 or later and assertions enabled.
For each m from 1 to 13 the program enumerates Nadler's realizable profiles,
constructs the children, checks closure and distinctness, and compares the
order of completion counts with that of surviving lengths at every depth
from 1 to m. It compares ordered trees by assigning equal identifiers to
equal lists of child identifiers. It checks sharpness, class counts, each
class size and the unit diagonal after the row differences of Corollary 4.
For m through 5 it also enumerates all legal site histories and verifies
inclusion and the front-insertion witness at each first difference.
The output gives m, total states and edges, then the class counts by depth.
The general proofs and the link to the Lean declarations are in the note.
