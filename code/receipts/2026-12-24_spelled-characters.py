"""nm001156: characters spelled per session (Zenodo 30084 Description.txt) vs the release's events (receipt).

python 2026-12-24_spelled-characters.py <nm001156 clone> <Zenodo 30084 dir: record.json + files/Description.txt, files/*.set>

Reads only the paths given: git-tracked events.tsv, README.md and annex pointers of the clone, and from
the Zenodo record Description.txt and the EEGLAB .set files present (header fields and event lists;
no signal values). Prints counts, event codes and the numbers in the .set name fields only.
"""

import collections
import hashlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd
import scipy.io

clone, zenodo = (Path(p) for p in sys.argv[1:3])
RUN, RUNS, N_CH = 165, 14, 19  # flashes per run (11 x 15, README), runs per session (Description.txt), channels


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


record = json.loads((zenodo / "record.json").read_text())
md5 = {f["key"]: f["checksum"].removeprefix("md5:") for f in record["files"]}
print("nm001156 origin/main:", git("rev-parse", "origin/main").strip(), "| HEAD:", git("rev-parse", "HEAD").strip())
desc = zenodo / "files" / "Description.txt"
print(f"Zenodo {record['doi']} Description.txt md5 = record:", hashlib.md5(desc.read_bytes()).hexdigest() == md5["Description.txt"])

# one Arabic line per session, in order; letters only (U+0621-U+064A)
lines = [line for line in desc.read_text(encoding="utf-8-sig").splitlines() if re.search("[ء-ي]", line)]
spelled = {ses: re.findall("[ء-ي]", line) for ses, line in enumerate(lines, 1)}
assert sorted(spelled) == [1, 2, 3, 4] and all(len(v) == RUNS for v in spelled.values()), spelled
for ses, chars in spelled.items():
    print(f"session {ses}: {len(chars)} characters:", " | ".join(f"{i} {c}" for i, c in enumerate(chars, 1)))

# events.tsv: 14 runs of 165 flashes, split by the gaps between flashes
events = {}
rows = []
for path in sorted(p for p in git("ls-files").split() if p.endswith("_events.tsv")):
    ev = pd.read_csv(clone / path, sep="\t")
    code = ev.trial_type.str.removeprefix("Comment/").astype(int).to_numpy()
    gaps = ev.onset.diff().to_numpy()[1:]
    long = gaps > 1.0
    key = path.split("/eeg/")[0]
    events[key] = code
    rows.append(dict(recording=key, rows=len(ev), codes="0/1" if set(code) <= {0, 1} else "1-11",
                     gaps_over_1s=int(long.sum()), at_rows=bool((gaps.nonzero()[0][long] + 1 == range(RUN, RUN * RUNS, RUN)).all())
                     if long.sum() == RUNS - 1 else False,
                     between_min=gaps[long].min(), between_max=gaps[long].max(), within_max=gaps[~long].max()))
table = pd.DataFrame(rows)
print(f"\nevents.tsv: {len(table)}; with {RUN * RUNS} rows: {(table.rows == RUN * RUNS).sum()}; with 13 gaps > 1 s exactly "
      f"after rows 165, 330, ..., 2145: {table.at_rows.sum()}; between-run gaps {table.between_min.min():.2f}-"
      f"{table.between_max.max():.2f} s; largest within-run gap {table.within_max.max():.2f} s")
print(table.groupby("codes").recording.agg(["size", list]).to_markdown())

fixed = {tuple(c) for c in events.values() if not set(c) <= {0, 1}}
print(f"\n1-11 coded recordings with the same code sequence: {len(fixed) == 1}")
(order,) = fixed
pairs = collections.defaultdict(set)
checks = []
for key, code in events.items():
    if not set(code) <= {0, 1}:
        continue
    ses = int(key[-2:])
    per_run = []
    for run in range(RUNS):
        sl = slice(run * RUN, (run + 1) * RUN)
        hit = collections.Counter(int(c) for c, t in zip(order[sl], code[sl]) if t == 1)
        checks.append(len(hit) == 2 and set(hit.values()) == {15} and min(hit) <= 5 < max(hit))
        pairs[spelled[ses][run]].add(tuple(sorted(hit)))
        per_run.append(tuple(sorted(hit)))
    print(f"{key} (session {ses}): fixed-order codes of the code-1 flashes, runs 1-14:", per_run)
print(f"runs whose code-1 flashes are 15 flashes each of one code 1-5 and one code 6-11 of the fixed order: "
      f"{sum(checks)} of {len(checks)}")
by_pair = collections.defaultdict(list)
for c, p in pairs.items():
    by_pair[min(p)].append(c)
print(f"characters of sessions 2-4 seen in these runs: {len(pairs)}; with a single code pair in every run, session and "
      f"recording: {sum(len(p) == 1 for p in pairs.values())}; distinct pairs: {len(by_pair)}; characters sharing a pair:",
      [cs for cs in by_pair.values() if len(cs) > 1])

# .set files present: identity with the NEMAR session and the numbers in their name fields
print("\n| Zenodo .set (md5 = record) | NEMAR | samples = .eeg annex size / (19 x 4) | event latencies = events.tsv sample + 1 "
      "| numbers in setname / filename / source EDF (comments) |\n|---|---|---|---|---|")
for f in sorted((zenodo / "files").glob("*.set")):
    subj, ses = (int(x) for x in re.fullmatch(r"Subject(\d+)[_-][Ss]ession(\d+)\.set", f.name).groups())
    key = f"sub-{subj:02d}/ses-{ses:02d}"
    eeg = git("ls-files", f"{key}/eeg/*_eeg.eeg").strip()
    size = int(re.search(r"-s(\d+)--", git("cat-file", "-p", f"origin/main:{eeg}")).group(1))
    E = scipy.io.loadmat(f, squeeze_me=True, struct_as_record=False, variable_names=["EEG"])["EEG"]
    lat = [int(round(e.latency)) for e in E.event]
    tsv = f"{key}/eeg/sub-{subj:02d}_ses-{ses:02d}_task-p300speller_events.tsv"
    same = (pd.read_csv(clone / tsv, sep="\t")["sample"].to_numpy() + 1 == lat).all() if (clone / tsv).exists() else "no events.tsv"
    nums = [re.findall(r"\d+", Path(str(s).replace("\\", "/")).name) for s in (E.setname, E.filename, E.comments)]
    print(f"| {f.name} ({hashlib.md5(f.read_bytes()).hexdigest() == md5[f.name]}) | {key} | {E.pnts == size // (N_CH * 4)} "
          f"| {same} | {' / '.join(','.join(n) for n in nums)} |")
print(f".set files read: {len(list((zenodo / 'files').glob('*.set')))} of {sum(k.endswith('.set') for k in md5)} in the record")

readme = git("show", "HEAD:README.md")
section = readme.split("## Spelled characters per session", 1)[-1] if "## Spelled characters per session" in readme else ""
cells = {int(m.group(1)): m.group(2).split(" | ") for m in re.finditer(r"^\| ses-0(\d) \| (.+?) \|\s*$", section, flags=re.M)}
if cells:
    print("\nREADME (HEAD) table = Description.txt:", all(cells[s][:RUNS] == spelled[s] for s in spelled))
