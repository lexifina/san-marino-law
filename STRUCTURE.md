# Structure

The law of San Marino from the Consiglio Grande e Generale: the acts of its Archivio Leggi, Decreti e Regolamenti in
one folder per type, the consolidated texts (testi coordinati) in `testi-coordinati/`, and a few shared files. The
folder names are the Consiglio's own Italian names for each kind of act.

## Top-level folders

- `<tipo>/<anno>/<numero>-<oggetto>/`: the acts of the Archivio, as published, one folder per act by type, year and
  number (`leggi/1974/059-dichiarazione-dei-diritti-dei-cittadini-e-dei-principi/`). The types:
  `leggi/` (1,971), `leggi-costituzionali/` (19), `leggi-qualificate/` (38), `decreti/` (4,385),
  `decreti-consiliari/` (587), `decreti-delegati/` (2,391), `decreti-legge/` (448), `decreti-reggenziali/` (441),
  `regolamenti/` (374), `statuti/` (12), `ordinanze/` (62), `notifiche/` (196), `errata-corrige/` (193),
  `verbali/` (3) and `altri-atti/` (75).
- `testi-coordinati/<materia>/`: the 65 testi coordinati, the Consiglio's consolidated texts by subject
  (`testi-coordinati/lavoro/`, `testi-coordinati/codice-della-strada/`, `testi-coordinati/nuovo-codice-penale/`), each
  with one folder per act it prints, named by kind, year and number (`testi-coordinati/lavoro/legge-1961-7/`).
- `data/`: tables (`acts.csv`: the acts in each testo coordinato; `amendments.csv`: the amending acts their notes name;
  `issues.csv`, `stats.json`, `verification.json`, `source-sha256.tsv`; `paths.json`: each testo coordinato's folder,
  by the name it had at the top of the repository until 2026-12-17, in the form the shared publisher reads).
- `tools/`: `in_force_on.py` reads a testo coordinato, one act in it or one article on a given day; `build/` holds the
  builder of the testi coordinati and its checks; `constitution/` the script that adds the Declaration of Citizens'
  Rights.
- `vulnerabilities/`: possible drafting mistakes found by global-law's detectors and checked by hand (its links point
  at the commit the detectors read, so they keep the old paths); `visualisations/`: a placeholder.

Until 2026-12-17 the 65 testi coordinati were at the top of the repository (`lavoro/`, `codice-della-strada/`). The
commit `Layout: the 65 testi coordinati from the top level into testi-coordinati/` moved them, file for file, with no
change to any text, so commits before it hold the old paths: `git log --follow
testi-coordinati/lavoro/legge-1961-7/art-23.md` follows a file across the move, and `tools/in_force_on.py` takes
either name (`lavoro` or `testi-coordinati/lavoro`) and reads either layout.

## Inside a folder

- An act of the Archivio: `art-<n>.md` per article, `intestazione.md` for the heading and preamble, `testo.md` when
  the act has no articles, `parte-<n>/` when an annexed text numbers its articles again.
- A testo coordinato: `title.md` (its title and update date), `index.txt` (its files in reading order), one folder
  per act with `intro.md` and `art-<n>.md` (`art-<n>--2.md` when an article number repeats in an annex), and
  `notes-uncalled.md` for footnotes nothing in the text calls. Footnotes keep the earlier wording and the amending act.

## Top-level files

- `README.md` (Italian) and `README.en.md`: what the repository is and the commands.
- `STRUCTURE.md`: this file. `REPRODUCE.md` and `SOURCES.md`: how it was built and from what.
- `laws.csv`: every testo coordinato with its folder, update date and source.
- `corpus.json`: describes the corpus for tools that read several Lexifina law repositories.
- `LICENSE`.

## How commits are dated

Each commit is dated noon in San Marino on the day its text took effect, with the `In-force:` trailer giving the day
exactly: for an act of the Archivio, the in-force day on its record card (or its own date when the card gives none;
acts before 1970 are committed on 1970-01-01, in date order); for a testo coordinato, the day it is "aggiornato al".
