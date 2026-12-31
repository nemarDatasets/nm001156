# Characters spelled per session (source Description.txt)

**Claim.** The source `Description.txt` gives 14 characters per session, one per run. On nm001156 `main` the file is omitted (`sourcedata/README`) and no file gives the spelled characters. At the PR head, a new README section transcribes them and states the run layout of the `*_events.tsv` files. The layout and the character order are checked against the release's own events.

**Source.**
- Zenodo record 10.5281/zenodo.30084 (CC0-1.0): `Description.txt` and the 18 of 39 EEGLAB `.set` files available here, each with an md5 equal to the record's checksum. A `.set` is read only for its `setname`, `filename`, `comments`, `pnts` and event latencies.
- nm001156 `main` 09390faabaa9b8ae32d6d7f3b644dbf3ffcf8061: the 37 `*_events.tsv` files and the annex keys of the `*_eeg.eeg` files. `README.md` is read at the PR head (the commit before the receipt commit).

**Method** (`2026-12-24_spelled-characters.py`; pandas, SciPy `loadmat`). "Code" is the number after `Comment/` in `trial_type`.
- Description.txt: the Arabic letters (U+0621-U+064A) of each of its four Arabic lines, in text order (14 per line; asserted).
- Run layout: gaps between consecutive onsets greater than 1 s, and their row positions.
- Order check: the 29 recordings with codes 1-11 share one code sequence (checked). For each run of the 8 recordings with codes 0/1, the script takes the codes of that shared sequence at the positions coded 1. It then checks that these are 15 flashes each of exactly one code 1-5 and one code 6-11, and that every Description.txt character gets one code pair in all runs, sessions and recordings.
- `.set` identity: `pnts` = `.eeg` annex size / (19 x 4), and event latencies = `events.tsv` `sample` + 1. The numbers in the `setname`, `filename` and `comments` (source EDF) fields are printed; the names themselves are not.

**Result** (script output):

```
nm001156 origin/main: 09390faabaa9b8ae32d6d7f3b644dbf3ffcf8061 | HEAD: 563986f9896afec9274f809affb69fbc3c6456ac
Zenodo 10.5281/zenodo.30084 Description.txt md5 = record: True
session 1: 14 characters: 1 ض | 2 س | 3 ق | 4 ل | 5 ع | 6 ن | 7 ح | 8 م | 9 أ | 10 ت | 11 و | 12 ر | 13 ب | 14 ه
session 2: 14 characters: 1 ذ | 2 خ | 3 ص | 4 ي | 5 د | 6 ث | 7 ف | 8 غ | 9 ج | 10 ظ | 11 ك | 12 ش | 13 ز | 14 ط
session 3: 14 characters: 1 ط | 2 ب | 3 ق | 4 ف | 5 ع | 6 ن | 7 ي | 8 د | 9 ك | 10 ت | 11 ب | 12 ل | 13 غ | 14 ة
session 4: 14 characters: 1 ف | 2 أ | 3 س | 4 ت | 5 س | 6 ق | 7 ي | 8 ن | 9 ا | 10 ك | 11 م | 12 و | 13 ه | 14 ا

events.tsv: 37; with 2310 rows: 37; with 13 gaps > 1 s exactly after rows 165, 330, ..., 2145: 37; between-run gaps 3.25-3.30 s; largest within-run gap 0.70 s
| codes   |   size | list                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|:--------|-------:|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0/1     |      8 | ['sub-01/ses-03', 'sub-05/ses-04', 'sub-06/ses-02', 'sub-06/ses-03', 'sub-08/ses-02', 'sub-08/ses-03', 'sub-08/ses-04', 'sub-10/ses-04']                                                                                                                                                                                                                                                                                                                                                                      |
| 1-11    |     29 | ['sub-01/ses-01', 'sub-01/ses-02', 'sub-02/ses-01', 'sub-02/ses-02', 'sub-02/ses-03', 'sub-02/ses-04', 'sub-03/ses-01', 'sub-03/ses-02', 'sub-03/ses-03', 'sub-03/ses-04', 'sub-04/ses-01', 'sub-04/ses-02', 'sub-04/ses-03', 'sub-04/ses-04', 'sub-05/ses-01', 'sub-05/ses-02', 'sub-05/ses-03', 'sub-06/ses-01', 'sub-06/ses-04', 'sub-07/ses-01', 'sub-07/ses-02', 'sub-07/ses-04', 'sub-08/ses-01', 'sub-09/ses-01', 'sub-09/ses-02', 'sub-09/ses-03', 'sub-10/ses-01', 'sub-10/ses-02', 'sub-10/ses-03'] |

1-11 coded recordings with the same code sequence: True
sub-01/ses-03 (session 3): fixed-order codes of the code-1 flashes, runs 1-14: [(5, 9), (4, 6), (5, 10), (1, 9), (3, 9), (1, 10), (3, 11), (3, 7), (4, 10), (3, 6), (4, 6), (3, 10), (2, 9), (3, 6)]
sub-05/ses-04 (session 4): fixed-order codes of the code-1 flashes, runs 1-14: [(1, 9), (5, 6), (4, 8), (3, 6), (4, 8), (5, 10), (3, 11), (1, 10), (5, 6), (4, 10), (2, 10), (4, 11), (5, 11), (5, 6)]
sub-06/ses-02 (session 2): fixed-order codes of the code-1 flashes, runs 1-14: [(2, 7), (4, 7), (2, 8), (3, 11), (3, 7), (2, 6), (1, 9), (2, 9), (1, 6), (4, 9), (4, 10), (3, 8), (5, 8), (5, 9)]
sub-06/ses-03 (session 3): fixed-order codes of the code-1 flashes, runs 1-14: [(5, 9), (4, 6), (5, 10), (1, 9), (3, 9), (1, 10), (3, 11), (3, 7), (4, 10), (3, 6), (4, 6), (3, 10), (2, 9), (3, 6)]
sub-08/ses-02 (session 2): fixed-order codes of the code-1 flashes, runs 1-14: [(2, 7), (4, 7), (2, 8), (3, 11), (3, 7), (2, 6), (1, 9), (2, 9), (1, 6), (4, 9), (4, 10), (3, 8), (5, 8), (5, 9)]
sub-08/ses-03 (session 3): fixed-order codes of the code-1 flashes, runs 1-14: [(5, 9), (4, 6), (5, 10), (1, 9), (3, 9), (1, 10), (3, 11), (3, 7), (4, 10), (3, 6), (4, 6), (3, 10), (2, 9), (3, 6)]
sub-08/ses-04 (session 4): fixed-order codes of the code-1 flashes, runs 1-14: [(1, 9), (5, 6), (4, 8), (3, 6), (4, 8), (5, 10), (3, 11), (1, 10), (5, 6), (4, 10), (2, 10), (4, 11), (5, 11), (5, 6)]
sub-10/ses-04 (session 4): fixed-order codes of the code-1 flashes, runs 1-14: [(1, 9), (5, 6), (4, 8), (3, 6), (4, 8), (5, 10), (3, 11), (1, 10), (5, 6), (4, 10), (2, 10), (4, 11), (5, 11), (5, 6)]
runs whose code-1 flashes are 15 flashes each of one code 1-5 and one code 6-11 of the fixed order: 112 of 112
characters of sessions 2-4 seen in these runs: 27; with a single code pair in every run, session and recording: 27; distinct pairs: 25; characters sharing a pair: [['ت', 'ة'], ['أ', 'ا']]

| Zenodo .set (md5 = record) | NEMAR | samples = .eeg annex size / (19 x 4) | event latencies = events.tsv sample + 1 | numbers in setname / filename / source EDF (comments) |
|---|---|---|---|---|
| Subject01_session01.set (True) | sub-01/ses-01 | True | True | 3 / 1 / 1 |
| Subject01_session02.set (True) | sub-01/ses-02 | True | True | 2 / 2 / 2 |
| Subject01_session03.set (True) | sub-01/ses-03 | True | True | 3 /  / 3 |
| Subject02_session01.set (True) | sub-02/ses-01 | True | True | 1 /  / 1 |
| Subject02_session03.set (True) | sub-02/ses-03 | True | True | 4 / 4 / 31 |
| Subject04-Session01.set (True) | sub-04/ses-01 | True | True | 1 / 1 / 1 |
| Subject04-Session04.set (True) | sub-04/ses-04 | True | True | 3 / 4 / 4 |
| Subject05-session01.set (True) | sub-05/ses-01 | True | True | 1 / 1 / 1 |
| Subject05-session02.set (True) | sub-05/ses-02 | True | True | 2 / 2 / 2 |
| Subject05-session04.set (True) | sub-05/ses-04 | True | True | 4 / 4 / 3 |
| Subject06-session01.set (True) | sub-06/ses-01 | True | True | 1 / 1 / 1 |
| Subject07-session01.set (True) | sub-07/ses-01 | True | True | 1 / 1 / 1 |
| Subject07-session02.set (True) | sub-07/ses-02 | True | True | 2 / 2 / 2 |
| Subject07-session04.set (True) | sub-07/ses-04 | True | True | 4 / 1 / 4 |
| Subject08-session01.set (True) | sub-08/ses-01 | True | True | 1 / 1 / 1 |
| Subject09-session02.set (True) | sub-09/ses-02 | True | True |  / 2 / 11 |
| Subject09-session03.set (True) | sub-09/ses-03 | True | True | 3 / 3 / 3 |
| Subject10-session03.set (True) | sub-10/ses-03 | True | True | 3 / 3 / 3 |
.set files read: 18 of 39 in the record

README (HEAD) table = Description.txt: True
```

**Coverage.** 37 of 37 `*_events.tsv` (all 85,470 rows), all 4 sessions of `Description.txt`, and the README table at the head (4 of 4 rows). The order check covers sessions 2-4 through the 8 recordings coded 0/1; session 1 has no such recording. 18 of 39 `.set` headers were read; the other 21 were not available here.
