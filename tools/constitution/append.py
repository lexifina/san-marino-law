"""Appends San Marino's constitutional laws in force to san-marino-law, next to the Declaration of Rights
(append-only: new commits on top of main; nothing is rewritten).

    python -X utf8 tools/constitution/append.py --repo DIR [--src DIR] [--readme FILE] [--dry-run --out DIR]

San Marino has no single constitutional charter. Its constitution is the Dichiarazione dei Diritti dei Cittadini e
dei Principi Fondamentali dell'Ordinamento Sammarinese (Legge 8 luglio 1974 n.59, as revised) and the leggi
costituzionali that, under its article 3-bis, "attuano i principi fondamentali sanciti nella presente
dichiarazione". The Declaration is already in dichiarazione-dei-diritti-dei-cittadini-e-dei/legge-costituzionale-
2025-2/ (the Consiglio Grande e Generale's testo coordinato, written by the repository's builder). This script adds
the leggi costituzionali in force that set up the constitutional organs, one folder each beside it:

    legge-costituzionale-2003-67/    Collegio Garante: responsabilita' dei membri
    legge-costituzionale-2004-41/    Collegio di Controllo della Finanza Pubblica
    legge-costituzionale-2005-183/   Congresso di Stato
    legge-costituzionale-2005-185/   Capitani Reggenti
    legge-costituzionale-2021-1/     La Magistratura (amended by Legge Costituzionale 21 marzo 2025 n.1)

1. Fetches each law's official PDF from the Consiglio Grande e Generale's Archivio Leggi, Decreti e Regolamenti
   into --src (or reads it from there) and checks its sha256.
2. Reads the PDFs with the small PDF reader below (standard library only: Flate, object streams, ToUnicode CMaps,
   simple-font encodings with Differences, text operators) and splits each law into intestazione.md (title and
   promulgation formula), art-<n>.md (one per article, "# Art. N", the rubric, the paragraphs; a TITOLO heading
   goes at the top of its first article) and chiusura.md (date and signatures). Wording, numbering and spelling are
   the PDF's (Legge Costituzionale n.183/2005 has no Article 11: its last article is Art. 12, as enacted); only the
   article headings are written uniformly ("Art.l" in the 2004 PDF is "# Art. 1").
3. Legge Costituzionale 7 dicembre 2021 n.1 gets two commits: as enacted, then as amended by Legge Costituzionale
   21 marzo 2025 n.1, art. 1 (Article 14: rubric and comma 1 replaced with the quoted text, comma 4 repealed and
   written "4. [ABROGATO]" as the Consiglio's testo coordinato writes it).
4. Gate: the article numbers expected for each law, and the 2025 wording present.
5. One commit per law and version, oldest first, credited to the law (an address that cannot exist), dated 12:00
   Europe/San_Marino on its in-force date, with In-force/Source/Kind trailers; then this script, and the README.md
   given with --readme (e.g. the copy already in the folder), in a commit by Lexifina. The committer is Lexifina,
   dated now and never before the current head. Commits are made with a temporary index (git plumbing), so a sparse
   or blob-less clone works. --dry-run writes the files under --out and makes no commit.

In-force dates: the 2021 and 2025 record cards give them; the 2003-2005 cards do not, so they are the
promulgation date ("addi'") plus the period each law sets after its legal publication (5 or 15 days).
"""
import argparse
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
import zlib
from pathlib import Path

BASE = 'https://www.consigliograndeegenerale.sm'
ARCH = BASE + '/on-line/home/archivio-leggi-decreti-e-regolamenti'
FILES = BASE + '/contents/instance18/files/document/'
COMMITTER = ('Lexifina', 'san-marino-law@lexifina.com')
FOLDER = 'testi-coordinati/dichiarazione-dei-diritti-dei-cittadini-e-dei'  # at the top level until 2026-12-17
UA = 'lexifina-law/1.0'

# key, title, date of the act, archive document id, PDF file, sha256, in-force date, its basis, articles
LAWS = [
    ('2003-67', 'Disciplina delle responsabilità dei membri del Collegio Garante', '27 maggio 2003',
     '17022827', '22827leggi_6383.pdf', '2f0093433a86e922bebb7617706115d1a83305cb3fdb803c06d8d7f4bebad5da',
     '2003-06-04', 'promulgated 30 May 2003; in force the fifth day after legal publication (art. 6)',
     [1, 2, 3, 4, 5, 6]),
    ('2004-41', 'Collegio di Controllo della Finanza Pubblica', '29 marzo 2004',
     '17022971', '22971leggi_6542.pdf', '07c962364ea3ebd7f9e469fc947f761be1ef0c1cb4012b5ffa6106056e5a5c7d',
     '2004-04-15', 'promulgated 31 March 2004; in force the fifteenth day after legal publication (art. 7)',
     [1, 2, 3, 4, 5, 6, 7]),
    ('2005-183', 'Legge costituzionale sul Congresso di Stato', '15 dicembre 2005',
     '17023308', '23308leggi_6894.pdf', 'bb6e4eaf07d849c6b0019da179b5452d413736562a5baa10ed814e4280977639',
     '2006-01-13', 'promulgated 29 December 2005; in force the fifteenth day after legal publication (art. 12)',
     [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]),
    ('2005-185', 'Legge costituzionale sui Capitani Reggenti', '16 dicembre 2005',
     '17023310', '23310leggi_6897.pdf', '0ff89116a39eea9baab82b0b03e9416acf6205ea7a9f08e7580e5a9a09f7bcc1',
     '2006-01-13', 'promulgated 29 December 2005; in force the fifteenth day after legal publication (art. 10)',
     [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    ('2021-1', 'La Magistratura. Ordinamento giudiziario e Consiglio giudiziario', '7 dicembre 2021',
     '17129069', '17129069LC001-2021.pdf', '4835df04ea7d98b0a17b857234be411dd47f310644f3bcb94b5f9ef6c63e45bb',
     '2021-12-23', 'record card: published 7 December 2021, in force 12 December, suspended by a request for a '
     'confirmatory referendum (10 December); Decreto Reggenziale 23 dicembre 2021 n.209 takes note of the Collegio '
     'Garante\'s sentence n.16 of 23 December 2021 declaring it inadmissible: "La Legge Costituzionale 7 dicembre '
     '2021 n.1 e\' pertanto in vigore"', list(range(1, 20))),
]
A2025 = ('2025-1', 'Modifiche all\'articolo 14 della Legge Costituzionale 7 dicembre 2021 n.1', '21 marzo 2025',
         '17151282', '17151282LC001-2025.pdf', '09b1525411897dee278c15121a2be8840687befb6bf0127c1e79ec2e9fa2ba10', '2025-03-26',
         'record card: published 21 March 2025, in force 26 March 2025', [1, 2, 3])
SHA = {}  # law key -> sha256 of the PDF read

# --------------------------------------------------------------------------------------------- PDF reader
WS = b' \t\r\n\f\x00'
DELIM = b'()<>[]{}/%'


class Ref:
    __slots__ = ('n',)

    def __init__(self, n):
        self.n = n


class Name(str):
    pass


class Op(str):
    pass


ESC = {b'n': b'\n', b'r': b'\r', b't': b'\t', b'b': b'\b', b'f': b'\f', b'(': b'(', b')': b')', b'\\': b'\\'}


def tokens(data, pos=0, end=None):
    end = len(data) if end is None else end
    i = pos
    while i < end:
        c = data[i:i + 1]
        if c in WS:
            i += 1
        elif c == b'%':
            while i < end and data[i:i + 1] not in b'\r\n':
                i += 1
        elif c == b'(':
            depth, j, out = 1, i + 1, bytearray()
            while depth:
                ch = data[j:j + 1]
                if ch == b'\\':
                    nx = data[j + 1:j + 2]
                    if nx in ESC:
                        out += ESC[nx]; j += 2
                    elif nx.isdigit():
                        k = j + 1
                        while k < j + 4 and data[k:k + 1].isdigit() and data[k:k + 1] < b'8':
                            k += 1
                        out.append(int(data[j + 1:k], 8) & 255); j = k
                    else:
                        j += 2
                    continue
                if ch == b'(':
                    depth += 1
                elif ch == b')':
                    depth -= 1
                    if not depth:
                        break
                out += ch; j += 1
            yield bytes(out); i = j + 1
        elif data[i:i + 2] in (b'<<', b'>>'):
            yield Op(data[i:i + 2].decode()); i += 2
        elif c == b'<':
            j = data.index(b'>', i)
            h = re.sub(rb'\s', b'', data[i + 1:j])
            yield bytes.fromhex((h + b'0' * (len(h) % 2)).decode()); i = j + 1
        elif c in b'[]{}':
            yield Op(c.decode()); i += 1
        elif c == b'/':
            j = i + 1
            while j < end and data[j:j + 1] not in WS and data[j:j + 1] not in DELIM:
                j += 1
            yield Name(re.sub(r'#([0-9a-fA-F]{2})', lambda m: chr(int(m.group(1), 16)), data[i + 1:j].decode('latin-1')))
            i = j
        else:
            j = i
            while j < end and data[j:j + 1] not in WS and data[j:j + 1] not in DELIM:
                j += 1
            w = data[i:j].decode('latin-1'); i = j
            if re.fullmatch(r'[+-]?(\d+\.?\d*|\.\d+)', w):
                yield float(w) if '.' in w else int(w)
            else:
                yield Op(w)


def parse_objects(it):
    stack = [[]]
    for t in it:
        if isinstance(t, Op):
            if t in ('[', '<<'):
                stack.append([t]); continue
            if t in (']', '>>'):
                items = stack.pop(); kind = items.pop(0)
                stack[-1].append(items if kind == '[' else {items[k]: items[k + 1] for k in range(0, len(items) - 1, 2)})
                continue
            if t == 'R':
                cur = stack[-1]; cur.pop(); n = cur.pop(); cur.append(Ref(n)); continue
            if t in ('true', 'false', 'null'):
                stack[-1].append({'true': True, 'false': False, 'null': None}[t]); continue
        stack[-1].append(t)
    return stack[0]


def content_tokens(data):
    """Content-stream tokens, with arrays (TJ operands, CMap ranges) assembled."""
    stack = []
    for t in tokens(data):
        if isinstance(t, Op) and t == '[':
            stack.append([]); continue
        if isinstance(t, Op) and t == ']':
            arr = stack.pop()
            if stack:
                stack[-1].append(arr)
            else:
                yield arr
            continue
        if stack:
            stack[-1].append(t)
        else:
            yield t


def mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2],
            a[2] * b[1] + a[3] * b[3], a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


# glyph names used by simple fonts' /Differences (Adobe Glyph List, the Latin subset these PDFs need)
GLYPH = {'quotesingle': "'", 'quoteright': '’', 'quoteleft': '‘', 'quotedblleft': '“', 'quotedblright': '”',
         'agrave': 'à', 'egrave': 'è', 'eacute': 'é', 'igrave': 'ì', 'iacute': 'í', 'ograve': 'ò', 'oacute': 'ó',
         'ugrave': 'ù', 'uacute': 'ú', 'Agrave': 'À', 'Egrave': 'È', 'Eacute': 'É', 'Igrave': 'Ì', 'Ograve': 'Ò',
         'Ugrave': 'Ù', 'endash': '–', 'emdash': '—', 'degree': '°', 'ordmasculine': 'º', 'ordfeminine': 'ª',
         'bullet': '•', 'ellipsis': '…', 'space': ' ', 'hyphen': '-', 'guillemotleft': '«', 'guillemotright': '»'}


class Pdf:
    def __init__(self, data):
        self.objs = {}
        for m in re.finditer(rb'(?<![0-9])(\d+)\s+(\d+)\s+obj\b', data):
            body = data[m.end():data.find(b'endobj', m.end())]
            s = re.search(rb'stream\r?\n', body)
            if s and b'endstream' in body:
                self.objs[int(m.group(1))] = (parse_objects(tokens(body[:s.start()]))[0],
                                              body[s.end():body.rfind(b'endstream')])
            else:
                vals = parse_objects(tokens(body))
                self.objs[int(m.group(1))] = (vals[0] if vals else None, None)
        for n, (head, raw) in list(self.objs.items()):
            if isinstance(head, dict) and head.get('Type') == 'ObjStm':
                d = self.stream(n); first = head['First']
                nums = parse_objects(tokens(d[:first]))
                for k in range(0, len(nums), 2):
                    nxt = nums[k + 3] if k + 3 < len(nums) else len(d) - first
                    vals = parse_objects(tokens(d, first + nums[k + 1], first + nxt))
                    self.objs.setdefault(nums[k], (vals[0] if vals else None, None))
        root = int(re.findall(rb'/Root\s+(\d+)\s+\d+\s+R', data)[-1])
        self.pages = []
        self._walk(self.get(self.get(Ref(root))['Pages']), {})

    def get(self, v):
        while isinstance(v, Ref):
            v = self.objs.get(v.n, (None, None))[0]
        return v

    def stream(self, n):
        head, raw = self.objs[n]
        length = self.get(head.get('Length'))
        if isinstance(length, int) and length <= len(raw):
            raw = raw[:length]
        flt = self.get(head.get('Filter'))
        for f in (flt if isinstance(flt, list) else [flt] if flt else []):
            if f != 'FlateDecode':
                raise ValueError(f'unsupported filter {f}')
            raw = zlib.decompressobj().decompress(raw)
        return raw

    def _walk(self, node, inherited):
        inh = dict(inherited)
        if 'Resources' in node:
            inh['Resources'] = node['Resources']
        if node.get('Type') == 'Pages':
            for kid in self.get(node['Kids']):
                self._walk(self.get(kid), inh)
        else:
            page = dict(inh); page.update(node); self.pages.append(page)

    def cmap(self, ref):
        toks = list(content_tokens(self.stream(ref.n))); m = {}; i = 0
        while i < len(toks):
            if toks[i] == 'beginbfchar':
                i += 1
                while toks[i] != 'endbfchar':
                    m[toks[i]] = toks[i + 1].decode('utf-16-be'); i += 2
            elif toks[i] == 'beginbfrange':
                i += 1
                while toks[i] != 'endbfrange':
                    lo, hi, dst = toks[i:i + 3]
                    a, b = int.from_bytes(lo, 'big'), int.from_bytes(hi, 'big')
                    for c in range(a, b + 1):
                        if isinstance(dst, list):
                            u = dst[c - a].decode('utf-16-be')
                        else:
                            u = (int.from_bytes(dst, 'big') + c - a).to_bytes(len(dst), 'big').decode('utf-16-be', 'replace')
                        m[c.to_bytes(len(lo), 'big')] = u
                    i += 3
            i += 1
        return m

    def simple_encoding(self, f):
        """byte -> text for a simple font without ToUnicode: cp1252 (WinAnsi; Standard agrees on ASCII), then the
        font's /Differences."""
        m = {bytes([c]): bytes([c]).decode('cp1252', 'replace') for c in range(256)}
        enc = self.get(f.get('Encoding'))
        if isinstance(enc, dict):
            code = 0
            for d in self.get(enc.get('Differences')) or []:
                if isinstance(d, int):
                    code = d
                else:
                    g = str(d)
                    m[bytes([code])] = GLYPH.get(g) or (chr(int(g[3:7], 16)) if g.startswith('uni') else
                                                         g if len(g) == 1 else '�')
                    code += 1
        return m

    def lines(self, pno):
        """Page pno (1-based) as lines, top to bottom: (y, [(x, text)]), one run per show operator (or per part of a
        TJ array split at a gap of half an em or more). Whitespace runs are kept (indent markers)."""
        page = self.pages[pno - 1]
        fonts = {}
        for name, ref in (self.get(self.get(page.get('Resources') or {}).get('Font')) or {}).items():
            f = self.get(ref)
            two = f.get('Subtype') == 'Type0'
            cm = self.cmap(f['ToUnicode']) if 'ToUnicode' in f else {}
            if not two:
                cm = {**self.simple_encoding(f), **cm}
            fonts[name] = (two, cm)
        if 'Contents' not in page:
            return []
        cont = page['Contents']
        refs = self.get(cont) if isinstance(self.get(cont), list) else [cont]
        data = b'\n'.join(self.stream(r.n) for r in refs)
        runs = []; font = None; tm = [1, 0, 0, 1, 0, 0]; tlm = list(tm); tl = 0; ctm = [1, 0, 0, 1, 0, 0]
        stack = []; args = []

        def decode(s):
            two, cm = fonts[font]; step = 2 if two else 1
            return ''.join(cm.get(s[k:k + step], '') for k in range(0, len(s), step))

        def show(parts):
            x, y = mul(tm, ctm)[4:6]; seg = ''
            for p in parts:
                if isinstance(p, bytes):
                    seg += decode(p)
                elif p <= -500:
                    runs.append((y, x, seg)); seg = ''
            runs.append((y, x, seg))

        def newline():
            nonlocal tlm, tm
            tlm = mul([1, 0, 0, 1, 0, -tl], tlm); tm = list(tlm)

        for t in content_tokens(data):
            if not isinstance(t, Op):
                args.append(t); continue
            if t == 'q': stack.append(list(ctm))
            elif t == 'Q': ctm = stack.pop() if stack else ctm
            elif t == 'cm': ctm = mul(args[-6:], ctm)
            elif t == 'BT': tm = [1, 0, 0, 1, 0, 0]; tlm = list(tm)
            elif t == 'Tf': font = args[-2]
            elif t == 'TL': tl = args[-1]
            elif t == 'Tm': tm = list(args[-6:]); tlm = list(tm)
            elif t in ('Td', 'TD'):
                if t == 'TD': tl = -args[-1]
                tlm = mul([1, 0, 0, 1, args[-2], args[-1]], tlm); tm = list(tlm)
            elif t == 'T*': newline()
            elif t == 'Tj': show([args[-1]])
            elif t in ("'", '"'): newline(); show([args[-1]])
            elif t == 'TJ': show(args[-1])
            args = []
        out = []
        for y, x, s in runs:
            if s:
                if out and abs(out[-1][0] - y) < 2:
                    out[-1][1].append((x, s))
                else:
                    out.append((y, [(x, s)]))
        return out


# --------------------------------------------------------------------------------------------- the laws
ART = re.compile(r'Art\.\s*([0-9]+|l)\s*')
TITLE = re.compile(r'(TITOLO|CAPO)\s+[IVXL]+\b')
CLOSE = re.compile(r'Dat[oa] dalla Nostra Residenza')
MARK = re.compile(r'(\d+\.|[a-z]\)|[a-z]\.|-|–|•)\s')


def clean(s):
    return re.sub(r'\s+', ' ', s.replace(' ', ' ').replace('ﬁ', 'fi').replace('ﬂ', 'fl')).strip()


def pdf_lines(path):
    """[(text, indent)] for the whole PDF; page numbers (a line of digits alone) dropped. indent: the line opens with
    a blank run (how the 2003-2004 PDFs mark a paragraph)."""
    pdf = Pdf(path.read_bytes())
    out = []
    for p in range(1, len(pdf.pages) + 1):
        for _, runs in pdf.lines(p):
            text = clean(''.join(s for _, s in runs))
            if not text or re.fullmatch(r'\d+', text):
                continue
            out.append((text, len(runs) > 1 and not runs[0][1].strip()))
    return out


def ends_sentence(s):
    return bool(re.search(r'[.;:]["”’»)]*$', s))


def paragraphs(lines):
    paras = []
    for text, indent in lines:
        new = (not paras or indent or MARK.match(text)
               or (ends_sentence(paras[-1]) and re.match(r'["“«‘(]?[A-ZÀÈÉÌÒÙ]', text)))
        if new:
            paras.append(text)
        else:  # a line ending in a hyphen right after a letter ends half of a compound (diritto-dovere)
            paras[-1] += ('' if re.search(r'[^\W\d_]-$', paras[-1]) else ' ') + text
    return paras


def parse(path):
    """{'head': [lines], 'arts': [(num, heading, rubric, [paragraphs])], 'tail': [lines]}"""
    lines = pdf_lines(path)
    start = next(i for i, (t, _) in enumerate(lines) if ART.fullmatch(t) or TITLE.match(t))
    end = next(i for i, (t, _) in enumerate(lines) if CLOSE.match(t))
    head = []
    for t, ind in lines[:start]:
        if head and not ind and not ends_sentence(head[-1]) and (
                re.match(r'[a-zà-ù]', t) or (len(head[-1]) >= 60 and not head[-1].isupper())):
            head[-1] += ' ' + t
        else:
            head.append(t)
    arts, heading, i = [], [], start
    while i < end:
        t, _ = lines[i]
        if TITLE.match(t):
            heading = [t]; i += 1
            while not ART.fullmatch(lines[i][0]):
                heading.append(lines[i][0]); i += 1
            continue
        m = ART.fullmatch(t)
        if not m:
            raise SystemExit(f'{path.name}: text outside an article: {t[:60]!r}')
        num = 1 if m.group(1) == 'l' else int(m.group(1))
        i += 1
        rubric = ''
        if lines[i][0].startswith('('):
            rubric = lines[i][0]; i += 1
            while not rubric.rstrip().endswith(')'):
                rubric += ('' if lines[i][0] == ')' else ' ') + lines[i][0]; i += 1
        j = i
        while j < end and not ART.fullmatch(lines[j][0]) and not TITLE.match(lines[j][0]):
            j += 1
        arts.append((num, ' '.join(heading), rubric, paragraphs(lines[i:j])))
        heading, i = [], j
    return {'head': head, 'arts': arts, 'tail': [t for t, _ in lines[end:]]}


def render(law):
    files = {'intestazione.md': '\n\n'.join(law['head']) + '\n', 'chiusura.md': '\n\n'.join(law['tail']) + '\n'}
    for num, heading, rubric, paras in law['arts']:
        top = (f'## {heading}\n\n' if heading else '') + f'# Art. {num}\n'
        files[f'art-{num}.md'] = top + (rubric + '\n' if rubric else '') + '\n' + '\n\n'.join(paras) + '\n'
    return files


def amend_2025(files, a2025):
    """Legge Costituzionale 21 marzo 2025 n.1, art. 1, applied to Article 14 of Legge Costituzionale n.1/2021."""
    a1 = next(p for n, _, _, p in a2025['arts'] if n == 1)
    rubric = re.search(r'“(\(Il Dirigente del Tribunale\))”', ' '.join(a1)).group(1)
    comma1 = re.search(r'^2\. Il comma 1 dell’articolo 14 .* è così sostituito: “(1\. Il Dirigente del Tribunale .*)”\.$',
                       '\n'.join(a1), re.M).group(1)
    assert any(p.startswith('3. È abrogato il comma 4 dell’articolo 14') for p in a1)
    t = files['art-14.md']
    t, n1 = re.subn(r'\n\(Il Magistrato Dirigente\)\n', f'\n{rubric}\n', t)
    t, n2 = re.subn(r'\n1\. Il Magistrato Dirigente è nominato[^\n]*\n', f'\n{comma1}\n', t)
    t, n3 = re.subn(r'\n4\. In circostanze eccezionali[^\n]*\n', '\n4. [ABROGATO]\n', t)
    assert (n1, n2, n3) == (1, 1, 1), (n1, n2, n3)
    out = dict(files)
    out['art-14.md'] = t
    return out


# --------------------------------------------------------------------------------------------- git
def fetch(src, law):
    path = src / f'lc-{law[0]}.pdf'
    if not path.exists():
        req = urllib.request.Request(FILES + law[4], headers={'User-Agent': UA})
        path.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    if sha != law[5]:
        sys.exit(f'{path.name}: sha256 {sha} is not the expected {law[5]}')
    SHA[law[0]] = sha
    return path


def git(repo, *args, env=None, inp=None):
    e = dict(os.environ); e.update(env or {})
    r = subprocess.run(['git', '-c', 'core.autocrlf=false', *args], cwd=repo, env=e, input=inp,
                       capture_output=True)
    if r.returncode:
        sys.exit(f'git {args[0]}: {r.stderr.decode("utf-8", "replace").strip()}')
    return r.stdout.decode('utf-8').strip()


def commit(repo, files, author, adate, message):
    """files: {repo path: text or None (delete)} on top of HEAD, through a temporary index."""
    with tempfile.TemporaryDirectory() as tmp:
        env = {'GIT_INDEX_FILE': str(Path(tmp) / 'index')}
        git(repo, 'read-tree', 'HEAD', env=env)
        for path, text in files.items():
            if text is None:
                git(repo, 'update-index', '--force-remove', '--', path, env=env)
                continue
            blob = git(repo, 'hash-object', '-w', '--stdin', inp=text.encode('utf-8'))
            git(repo, 'update-index', '--add', '--cacheinfo', f'100644,{blob},{path}', env=env)
        tree = git(repo, 'write-tree', env=env)
    head = git(repo, 'rev-parse', 'HEAD')
    head_ct = int(git(repo, 'log', '-1', '--format=%ct', 'HEAD'))
    now = max(int(dt.datetime.now(dt.timezone.utc).timestamp()), head_ct)
    env = {'GIT_AUTHOR_NAME': author[0], 'GIT_AUTHOR_EMAIL': author[1], 'GIT_AUTHOR_DATE': adate,
           'GIT_COMMITTER_NAME': COMMITTER[0], 'GIT_COMMITTER_EMAIL': COMMITTER[1],
           'GIT_COMMITTER_DATE': f'{now} +0000'}
    sha = git(repo, 'commit-tree', tree, '-p', head, '-F', '-', env=env, inp=message.encode('utf-8'))
    git(repo, 'update-ref', 'HEAD', sha, head)
    return sha


def noon(day):
    """12:00 Europe/San_Marino (CET; CEST from the last Sunday of March to the last Sunday of October)."""
    d = dt.date.fromisoformat(day)

    def last_sunday(month):
        x = dt.date(d.year, month, 31)
        return x - dt.timedelta(days=(x.weekday() + 1) % 7)
    off = '+02:00' if last_sunday(3) <= d < last_sunday(10) else '+01:00'
    return f'{day}T12:00:00{off}'


def author(law):
    y, n = law[0].split('-')
    return (f'Legge costituzionale {law[2]} n. {n}', f'lc-{y}-{n}@consigliograndeegenerale-sm.invalid')


def message(law, files, amended=None):
    y, n = law[0].split('-')
    arts = sorted(int(k[4:-3]) for k in files if k.startswith('art-'))
    if amended:
        a = amended
        subject = (f'Legge Costituzionale 7 dicembre 2021 n.1, as amended by Legge Costituzionale 21 marzo 2025 n.1, '
                   f'in force {a[6]}')
        body = ('Article 14 of the Legge Costituzionale on the judiciary as amended by article 1 of Legge '
                'Costituzionale 21 marzo 2025 n.1: the rubric becomes "(Il Dirigente del Tribunale)", comma 1 is '
                'replaced (the Dirigente del Tribunale is appointed for five years, renewable once, and may be '
                'chosen outside the San Marino judiciary), comma 4 is repealed ("4. [ABROGATO]", as the Consiglio '
                'writes it in its testo coordinato). Article 1(4) of the 2025 law, which reads every reference to '
                'the "Magistrato Dirigente" as one to the "Dirigente del Tribunale", changes no wording.\n\n'
                'Text: the 2025 law\'s official PDF; the result was checked against the Consiglio\'s "Raccolta '
                'Coordinata in Materia di Ordinamento Giudiziario" (aggiornamento a maggio 2026).')
        trailers = [('Amends', f'legge-costituzionale-{y}-{n}'), ('In-force', a[6]), ('In-force-basis', a[7]),
                    ('Articles', len(arts)), ('Source', f'{ARCH}/documento{a[3]}.html'),
                    ('Source-pdf', FILES + a[4]), ('Source-sha256', SHA[a[0]])]
    else:
        subject = f'Legge Costituzionale {law[2]} n.{n} - {law[1]}, in force {law[6]}'
        body = (f'Legge Costituzionale {law[2]} n.{n}, "{law[1]}", as enacted, in {FOLDER}/legge-costituzionale-'
                f'{y}-{n}/: the title and promulgation formula (intestazione.md), Articles '
                f'{", ".join(map(str, arts))} (art-<n>.md) and the date and signatures (chiusura.md).\n\n'
                'Text: the official PDF in the Consiglio Grande e Generale\'s Archivio Leggi, Decreti e '
                'Regolamenti, read from its text layer.')
        trailers = [('In-force', law[6]), ('In-force-basis', law[7]), ('Articles', len(arts)),
                    ('Source', f'{ARCH}/documento{law[3]}.html'), ('Source-pdf', FILES + law[4]),
                    ('Source-sha256', SHA[law[0]])]
    trailers.append(('Kind', 'constitution'))
    return f'{subject}\n\n{body}\n\n' + '\n'.join(f'{k}: {v}' for k, v in trailers) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path, required=True)
    ap.add_argument('--src', type=Path, default=Path('src'))
    ap.add_argument('--out', type=Path, help='with --dry-run: write the files here')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--readme', type=Path, help='README.md to commit with this script (default: write none)')
    args = ap.parse_args()
    args.src.mkdir(parents=True, exist_ok=True)
    versions = []
    for law in LAWS:
        parsed = parse(fetch(args.src, law))
        got = [a[0] for a in parsed['arts']]
        if got != law[8]:
            sys.exit(f'{law[0]}: articles {got}, expected {law[8]}')
        files = render(parsed)
        versions.append((law, files, None))
        if law[0] == '2021-1':
            a2025 = parse(fetch(args.src, A2025))
            if [a[0] for a in a2025['arts']] != A2025[8]:
                sys.exit('2025-1: articles')
            new = amend_2025(files, a2025)
            assert 'Il Dirigente del Tribunale è nominato dal Consiglio Giudiziario' in new['art-14.md']
            versions.append((law, new, A2025))
    if args.dry_run:
        for law, files, amended in versions:
            d = (args.out or Path('out')) / (f'legge-costituzionale-{law[0]}' + ('-2025' if amended else ''))
            d.mkdir(parents=True, exist_ok=True)
            for k, v in files.items():
                (d / k).write_text(v, encoding='utf-8', newline='\n')
        print('dry run:', ', '.join(f'{law[0]}{"+2025" if a else ""} ({len(f)} files)' for law, f, a in versions))
        return
    for law, files, amended in versions:
        y, n = law[0].split('-')
        folder = f'{FOLDER}/legge-costituzionale-{y}-{n}'
        date = (amended or law)[6]
        who = author(amended or law)
        sha = commit(args.repo, {f'{folder}/{k}': v for k, v in files.items()}, who, noon(date),
                     message(law, files, amended))
        print(sha[:10], folder, date)
    extra = {'tools/constitution/append.py': Path(__file__).read_text(encoding='utf-8')}
    if args.readme:
        extra[f'{FOLDER}/README.md'] = args.readme.read_text(encoding='utf-8')
    sha = commit(args.repo, extra, COMMITTER, dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+00:00'),
                 'Constitution: README and tools/constitution/append.py\n\n'
                 f'{FOLDER}/README.md lists the constitutional block (the Declaration of Rights and the leggi '
                 'costituzionali in force), the version, source and sha256 of each text, and what is not held. '
                 'tools/constitution/append.py fetches the official PDFs and recreates the leggi costituzionali '
                 'folders and their commits.\n')
    print(sha[:10], 'README + tool')


if __name__ == '__main__':
    main()
