# The constitution of San Marino

San Marino has no single constitutional charter. Its constitution is the **Dichiarazione dei Diritti dei Cittadini e
dei Principi Fondamentali dell'Ordinamento Sammarinese** (Legge 8 luglio 1974 n.59, as revised) together with the
**leggi costituzionali**, which under its article 3-bis "attuano i principi fondamentali sanciti nella presente
dichiarazione" and are passed by two thirds of the members of the Consiglio Grande e Generale (or by an absolute
majority and a confirmatory referendum). This folder holds the Declaration and the leggi costituzionali in force
that set up the constitutional organs, one subfolder each, one file per article.

| Folder | Act | Version held | In force | Official source |
|---|---|---|---|---|
| `legge-costituzionale-2025-2/` | Dichiarazione dei Diritti (Legge 8 luglio 1974 n.59), with the other acts of the Consiglio's testo coordinato | testo coordinato "aggiornato al 26 settembre 2025": revised by Legge 19 settembre 2000 n.95, Legge 26 febbraio 2002 n.36, Legge Costituzionale 28 aprile 2005 n.61, Legge di Revisione Costituzionale 14 dicembre 2005 n.182, Legge Costituzionale 22 luglio 2011 n.1, Legge di Revisione Costituzionale 28 marzo 2019 n.1 and Legge Costituzionale 26 settembre 2025 n.2 (article 2-bis: the official anthem "Terra di Libertà") | 2025-10-11 | [documento17085085](https://www.consigliograndeegenerale.sm/on-line/documento17085085.html) |
| `legge-costituzionale-2003-67/` | Legge Costituzionale 27 maggio 2003 n.67, Disciplina delle responsabilità dei membri del Collegio Garante | as enacted (not amended) | 2003-06-04 | [documento17022827](https://www.consigliograndeegenerale.sm/on-line/home/archivio-leggi-decreti-e-regolamenti/documento17022827.html) |
| `legge-costituzionale-2004-41/` | Legge Costituzionale 29 marzo 2004 n.41, Collegio di Controllo della Finanza Pubblica | as enacted (not amended) | 2004-04-15 | [documento17022971](https://www.consigliograndeegenerale.sm/on-line/home/archivio-leggi-decreti-e-regolamenti/documento17022971.html) |
| `legge-costituzionale-2005-183/` | Legge Costituzionale 15 dicembre 2005 n.183, Legge costituzionale sul Congresso di Stato | as enacted (not amended); Articles 1-10 and 12 (the law has no Article 11) | 2006-01-13 | [documento17023308](https://www.consigliograndeegenerale.sm/on-line/home/archivio-leggi-decreti-e-regolamenti/documento17023308.html) |
| `legge-costituzionale-2005-185/` | Legge Costituzionale 16 dicembre 2005 n.185, Legge costituzionale sui Capitani Reggenti | as enacted (not amended) | 2006-01-13 | [documento17023310](https://www.consigliograndeegenerale.sm/on-line/home/archivio-leggi-decreti-e-regolamenti/documento17023310.html) |
| `legge-costituzionale-2021-1/` | Legge Costituzionale 7 dicembre 2021 n.1, La Magistratura. Ordinamento giudiziario e Consiglio giudiziario | as amended by Legge Costituzionale 21 marzo 2025 n.1 (Article 14); the enacted text is the commit before | 2025-03-26 (enacted text: 2021-12-23) | [documento17129069](https://www.consigliograndeegenerale.sm/on-line/home/archivio-leggi-decreti-e-regolamenti/documento17129069.html), [documento17151282](https://www.consigliograndeegenerale.sm/on-line/home/archivio-leggi-decreti-e-regolamenti/documento17151282.html) (2025) |

The Declaration's folder is written by the repository's builder from the Consiglio's testo coordinato. The leggi
costituzionali are the official PDFs of the Archivio Leggi, Decreti e Regolamenti (text layer), written by
`tools/constitution/append.py`: per law, `intestazione.md` (title and promulgation formula), `art-<n>.md` ("# Art. N",
the rubric, the paragraphs; a TITOLO heading at the top of its first article) and `chiusura.md` (date and
signatures). Wording and spelling are the PDF's; the Consiglio's testi coordinati (Congresso di Stato, aggiornato al 3
agosto 2018; Istituto Reggenziale, aggiornato al 5 agosto 2019; Ordinamento Giudiziario, aggiornamento a maggio 2026)
agree word for word except for editorial touches there (for example "le modalità" and "rappresentanti" where the
enacted texts of n.183/2005 art. 9 and n.185/2005 art. 3 print "lemodalità" and "rappresentaNti").

In-force dates: the record cards give them for 2021 and 2025. For n.1/2021 the card's 12 December 2021 was suspended
by a request for a confirmatory referendum; Decreto Reggenziale 23 dicembre 2021 n.209 records the Collegio Garante's
sentence n.16 of that day declaring it inadmissible and that the law "è pertanto in vigore". The 2003-2005 cards give
no in-force date: the dates above are the promulgation date ("addì") plus the period each law sets after its legal
publication (5 days for n.67/2003, 15 for the others). Legge Costituzionale n.183/2005 applied from the XXVI
legislature (its art. 12).

## Sources

Retrieved 2026-12-10 from the Consiglio Grande e Generale (https://www.consigliograndeegenerale.sm), Segreteria
Istituzionale. Reuse: Legge 25 gennaio 1991 n.8, art. 98(f) (acts of the State).

| File | sha256 |
|---|---|
| [22827leggi_6383.pdf](https://www.consigliograndeegenerale.sm/contents/instance18/files/document/22827leggi_6383.pdf) (n.67/2003) | `2f0093433a86e922bebb7617706115d1a83305cb3fdb803c06d8d7f4bebad5da` |
| [22971leggi_6542.pdf](https://www.consigliograndeegenerale.sm/contents/instance18/files/document/22971leggi_6542.pdf) (n.41/2004) | `07c962364ea3ebd7f9e469fc947f761be1ef0c1cb4012b5ffa6106056e5a5c7d` |
| [23308leggi_6894.pdf](https://www.consigliograndeegenerale.sm/contents/instance18/files/document/23308leggi_6894.pdf) (n.183/2005) | `bb6e4eaf07d849c6b0019da179b5452d413736562a5baa10ed814e4280977639` |
| [23310leggi_6897.pdf](https://www.consigliograndeegenerale.sm/contents/instance18/files/document/23310leggi_6897.pdf) (n.185/2005) | `0ff89116a39eea9baab82b0b03e9416acf6205ea7a9f08e7580e5a9a09f7bcc1` |
| [17129069LC001-2021.pdf](https://www.consigliograndeegenerale.sm/contents/instance18/files/document/17129069LC001-2021.pdf) (n.1/2021) | `4835df04ea7d98b0a17b857234be411dd47f310644f3bcb94b5f9ef6c63e45bb` |
| [17151282LC001-2025.pdf](https://www.consigliograndeegenerale.sm/contents/instance18/files/document/17151282LC001-2025.pdf) (n.1/2025) | `09b1525411897dee278c15121a2be8840687befb6bf0127c1e79ec2e9fa2ba10` |
| [documento17085085](https://www.consigliograndeegenerale.sm/on-line/documento17085085.html) (testo coordinato, Declaration; ZIP) | `4fd4fd0a52e70d09fe195443e9191f6ac1e55839557afa924e533c044680a249` |
| [documento17088818](https://www.consigliograndeegenerale.sm/on-line/documento17088818.html) (Ordinamento Giudiziario; ZIP) | `9e4a46a82f352d9917c54f407544c311b2901a4fe95d93e436908cb0430e567e` |
| [documento17109921](https://www.consigliograndeegenerale.sm/on-line/documento17109921.html) (Congresso di Stato; PDF) | `195e9818f304fc20004014a40350eee1bd6636cf004ecbb812b5a22e73ec3e75` |
| [documento17107232](https://www.consigliograndeegenerale.sm/on-line/documento17107232.html) (Istituto Reggenziale; PDF) | `a84a911d1fa1f1c18e40c625d34afc9fbc1e538f51298837b3152f8320e1c991` |

## Not held here

- Leggi costituzionali that each set up one commission of inquiry: Legge Costituzionale 14 giugno 2019 n.2 (Commissione
  Consiliare d'Inchiesta on Banca CIS and the banking crises; amended by Legge Costituzionale 22 luglio 2020 n.1) and
  Legge Costituzionale 1 giugno 2026 n.1 (Commissione Consiliare d'Inchiesta on the sale of Ente Cassa di Faetano
  holdings). Their enacted texts are in `leggi-costituzionali/`.
- Amending laws, already part of the texts above: Legge Costituzionale 28 aprile 2005 n.61, Legge di Revisione
  Costituzionale 14 dicembre 2005 n.182, Legge Costituzionale 22 luglio 2011 n.1, Legge di Revisione Costituzionale
  28 marzo 2019 n.1, Legge Costituzionale 26 settembre 2025 n.2, Legge Costituzionale 21 marzo 2025 n.1.
- Repealed: Legge Costituzionale 25 febbraio 2004 n.27 (by n.41/2004, art. 6); Legge Costituzionale 30 ottobre 2003
  n.144 with its amendments, Leggi Costituzionali 16 settembre 2011 n.2, 18 gennaio 2012 n.1 (Corte per il Trust,
  now in n.1/2021 art. 2) and 3 dicembre 2020 n.2 (by n.1/2021, art. 18).
- Leggi qualificate, which under article 3-bis "disciplinano il funzionamento degli organi costituzionali nonché gli
  istituti di democrazia diretta" by absolute majority, below the constitutional laws: among them Legge Qualificata
  25 aprile 2003 n.55 (Collegio Garante), 15 dicembre 2005 n.184 (Congresso di Stato), 16 dicembre 2005 n.186
  (Capitani Reggenti), 29 maggio 2013 n.1 (referendum and popular initiative) and 3 agosto 2018 n.3 (Regolamento del
  Consiglio Grande e Generale). They are in the repository's testi coordinati folders and in `leggi-qualificate/`.
