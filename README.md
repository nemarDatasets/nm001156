[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001156-blue)](https://doi.org/10.82901/nemar.nm001156)

# EEG data for P300 speller

## Dataset overview

Raw continuous 19-channel scalp EEG recordings (`DatasetType: "raw"`, `500.0 Hz`, `0.1–80.0 Hz` acquisition bandpass, converted from EEGLAB `.set` to IEEE float32 BrainVision `.vhdr/.vmrk/.eeg`) from 10 healthy right-handed adults (`sub-01`..`sub-10`, `39` session recordings across `ses-01`..`ses-04`, `task-p300speller`) operating a `5x6` Arabic-letter visual P300 speller at Mazloum Hospital, Tripoli, Lebanon:

- Upstream Zenodo release: Aya Kabbara, https://doi.org/10.5281/zenodo.30084 (`CC0-1.0`, Version `1`)
- Companion article: Aya Kabbara, Mohamad Khalil, Wassim El-Falou, Hassan Eid, and Mahmoud Hassan (2016), *PLOS ONE* 11(1):e0146282, https://doi.org/10.1371/journal.pone.0146282

Total duration across all 39 recordings is `6.9289 hours` (`6.93 hours`) measured directly from the BrainVision headers. Each of the 39 recordings contains `19` EEG channels (`Fp1`, `Fp2`, `F3`, `F4`, `C3`, `C4`, `P3`, `P4`, `O1`, `O2`, `F7`, `F8`, `T3`, `T4`, `T5`, `T6`, `Fz`, `Cz`, `Pz`; `0` EOG, `0` ECG, `0` EMG, `0` MISC, `0` TRIG) sampled at `500.0 Hz` (`EEGReference` is `n/a`; 10 recordings preserve upstream `EEG <Ch>-REF` channel labels in `*_channels.tsv` while 29 use `<Ch>`).

## Directory layout

```
.
├── README
├── CHANGES
├── LICENSE
├── dataset_description.json
├── events.json
├── participants.json
├── participants.tsv
├── sourcedata/
│   └── README
├── derivatives/
│   └── neuralreport/          # NeuralReport QC (README.md, dataset_description.json, report.html, summary.json)
└── sub-01/ ... sub-10/        # 10 subjects; ses-01..ses-04 (sub-09 has ses-01..ses-03; 39 sessions total)
    └── ses-01/ ... ses-04/
        ├── sub-<ID>_ses-<SES>_scans.tsv
        └── eeg/
            ├── sub-<ID>_ses-<SES>_task-p300speller_eeg.{vhdr,vmrk,eeg,json}
            ├── sub-<ID>_ses-<SES>_task-p300speller_channels.tsv
            └── sub-<ID>_ses-<SES>_task-p300speller_events.tsv   # present on 37/39 recordings
```

## Task label key and session layout

- `task-p300speller`: `5x6` Arabic-alphabet visual P300 speller (`11` row/column intensifications repeated `15` times per character; `150 ms` flash, `250 ms` ISI). Sessions `ses-01` and `ses-02` presented separated Arabic characters, while `ses-03` and `ses-04` spelled complete Arabic words (`Subject09` has `ses-01..ses-03` only in Zenodo `30084`).
- `37` of the `39` session recordings contain embedded event markers (`sub-01_ses-04` and `sub-07_ses-03` have `0` events in the upstream `.set` files and therefore no `*_events.tsv`). During `pybv` BrainVision export, the `12` distinct upstream marker codes (`0`..`11`, `85,470` total events across `37` files) received a `'Comment/'` prefix (`Comment/0`..`Comment/11`), with consistent 1-to-1 numeric `value` codes `1..12` (`Comment/0`=`1` through `Comment/11`=`12`). Because exact per-code stimulus/row/column assignments are not tabulated in the paper, all `12` levels are marked `'not documented upstream'` in root `events.json`.

## Spelled characters per session (added in 1.0.8)

The source deposit's `Description.txt` (Zenodo `10.5281/zenodo.30084`, CC0-1.0) gives the characters spelled in each session: 14 runs per session, one character per run, in this order.

| Session | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ses-01 | ض | س | ق | ل | ع | ن | ح | م | أ | ت | و | ر | ب | ه |
| ses-02 | ذ | خ | ص | ي | د | ث | ف | غ | ج | ظ | ك | ش | ز | ط |
| ses-03 | ط | ب | ق | ف | ع | ن | ي | د | ك | ت | ب | ل | غ | ة |
| ses-04 | ف | أ | س | ت | س | ق | ي | ن | ا | ك | م | و | ه | ا |

Sessions 1 and 2 spell separate characters, session 3 the short words طب - قف - عن - يد - كتب - لغة, and session 4 the word فأستسقيناكموها. In each of the 37 `*_events.tsv`, run *k* is rows 165(*k* - 1) + 1 to 165*k*: the 2310 rows form 14 groups of 165 flashes, separated by pauses of 3.25-3.30 s, and flashes within a group are at most 0.70 s apart.

Eight recordings of sessions 2-4 have only the `trial_type` values `Comment/0` and `Comment/1`, and they agree with this order. In every run, their `Comment/1` flashes fall at the positions of 15 flashes of one of `Comment/1`-`Comment/5` and 15 flashes of one of `Comment/6`-`Comment/11` in the flash sequence that the other 29 recordings share. Each character always gets the same two codes, across runs, sessions and recordings (27 characters, 25 code pairs; ت/ة and ا/أ share a pair).

The EEGLAB header of the source file of `sub-02/ses-03` (`Subject02_session03.set`) gives session 4 in its set name and file name. Its events (`Comment/1`-`Comment/11`) cannot confirm the session. Receipt: `code/receipts/2026-12-24_spelled-characters.md`.

## Participant count and omitted files (`sourcedata/README`)

Participant count: All 10 right-handed adult participants (5 males, 5 females, ages 20-30 years) in Kabbara et al. (2016) and Zenodo 30084 are present as sub-01..sub-10 (39 session recordings total; Subject09 session 4 is absent in Zenodo 30084). Companion summary `Description.txt` (`1.2 KB`) is omitted from the BIDS tree.

## Acquisition

EEG was recorded on a 19-channel `NicoletOne` Neurodiagnostic system (`Natus / Nicolet`, international 10-20 montage, forehead ground, impedance `<5 kΩ`, `500.0 Hz`, `50 Hz` mains, `0.1–80.0 Hz` hardware bandpass).

## Quality-control derivatives

- `derivatives/neuralreport/` contains the 4-file automated BIDS quality-control report (`summary.json`, `report.html`, `dataset_description.json`, and `README.md`) generated during NEMAR curation; it is not upstream data.

## Licence and ethics approvals

- Licence: `CC0-1.0` (official CC0 1.0 Universal Public Domain Dedication in `LICENSE`, matching Zenodo `10.5281/zenodo.30084`).
- Ethics approval (from Kabbara et al., 2016, https://doi.org/10.1371/journal.pone.0146282, recorded verbatim in `dataset_description.json` `EthicsApprovals`): "This study was approved by the Local Ethics Committee at Mazloum Hospital, Lebanon. Subjects provided written informed consent before their participation."
