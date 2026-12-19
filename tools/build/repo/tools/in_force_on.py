"""Print a San Marino testo coordinato, one act in it, or one article, as this repository has it on a date.

    python tools/in_force_on.py 2026-10-01 codice-di-procedura-penale-2-gennaio-1878                    # the whole text
    python tools/in_force_on.py 2026-10-01 patrocinio-gratuito/legge-1884-12-20                         # one act in it
    python tools/in_force_on.py 2026-10-01 nuovo-codice-penale/legge-1974-17 art-1                      # one article

Reads the `In-force:` trailers (the "aggiornato al" date of each edition, or an act's own date); a commit whose
In-force a later correction commit fixes (Kind: correction, Supersedes: <that commit>) is read on the correction's
In-force day. The Consiglio Grande e Generale keeps
only the current edition, so a date before a text's edition has no version here. The texts are in
testi-coordinati/<subject>/; until 2026-12-17 each was at the top level (<subject>/), so commits before then hold it
there. A text may be named either way (lavoro or testi-coordinati/lavoro). Standard library only.
"""
import subprocess
import sys

TOP = 'testi-coordinati'


def git(*args: str) -> str:
    return subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8', check=True).stdout


def exists(commit: str, path: str) -> bool:
    return bool(subprocess.run(['git', 'ls-tree', '--name-only', commit, '--', path], capture_output=True,
                               text=True, encoding='utf-8').stdout.strip())


_REDATED: dict = {}


def redated(branch: str) -> dict[str, str]:
    """{commit: in-force day} from the correction commits on branch (Kind: correction) that name the commit in a
    Supersedes trailer: its own In-force was wrong, and the correction's In-force is the day its text took effect. The
    commit keeps its place in the history; the newest correction wins."""
    key = branch
    if key not in _REDATED:
        fmt = '%(trailers:key=Supersedes,valueonly,separator=%x1f)%x1e%(trailers:key=In-force,valueonly,separator=)%x1d'
        out: dict[str, str] = {}
        for rec in git('log', '--no-merges', '--grep=^Kind: *correction', f'--format={fmt}', branch).split('\x1d'):
            sup, _, day = rec.strip('\n').partition('\x1e')
            for h in sup.split('\x1f'):
                if h.strip() and day.strip():
                    out.setdefault(h.strip(), day.strip())
        _REDATED[key] = out
    return _REDATED[key]


def commit_on(day: str, *paths: str) -> tuple[str | None, str | None]:
    """The last commit on or before `day` that touched one of `paths`, and the earliest date known for them."""
    fmt = '%H%x1f%(trailers:key=In-force,valueonly,separator=)'
    earliest = None
    fix = redated('main')
    for line in git('log', '--first-parent', f'--format={fmt}', 'main', '--', *paths).splitlines():
        h, d = (line.split('\x1f') + [''])[:2]
        d = fix.get(h, d.strip())
        if not d:
            continue
        earliest = d
        if d <= day:
            return h, d
    return None, earliest


def main() -> None:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    day, where = sys.argv[1], sys.argv[2].strip('/')
    if where.startswith(TOP + '/'):
        where = where[len(TOP) + 1:]
    unit = sys.argv[3] if len(sys.argv) > 3 else None
    if unit and unit.endswith('.md'):
        unit = unit[:-3]
    rel = f'{where}/{unit}.md' if unit else where
    h, earliest = commit_on(day, f'{TOP}/{rel}', rel)
    if not h:
        if earliest:
            sys.exit(f'{TOP}/{rel}: no version on or before {day}; the record starts at {earliest}, the edition the '
                     'Consiglio Grande e Generale publishes (it keeps no earlier edition)')
        sys.exit(f'{TOP}/{rel}: not found')
    text, _, act = where.partition('/')
    base = f'{TOP}/{text}' if exists(h, f'{TOP}/{text}') else text  # the folder in that commit: now, or before the move
    if unit:
        sys.stdout.write(git('show', f'{h}:{base}/{rel.partition("/")[2]}'))
        return
    names = [n for n in git('show', f'{h}:{base}/index.txt').splitlines() if n]
    if act:
        names = [n for n in names if n.startswith(act + '/')]
    for n in names:
        sys.stdout.write(git('show', f'{h}:{base}/{n}') + '\n')


if __name__ == '__main__':
    main()
