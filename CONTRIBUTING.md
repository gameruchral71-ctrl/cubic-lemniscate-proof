# Contributing

Reports of errors are the most useful contribution. If a step in the proof, the paper or the code looks wrong, open an issue with the "Possible error" template. We fix confirmed errors publicly and say so in the README.

To check the proof yourself:

```bash
pip install -r requirements.txt
python3 sanity_checks.py | python3 ci/check_sanity.py     # seconds
python3 part1_small_alpha.py 0.02 40                      # ~3 min
for k in 0 1 2 3; do ci/run_part2_chunk.sh $k & done; wait   # ~80 CPU-minutes, four chunks in parallel
pip install pytest && python3 -m pytest                   # fast unit tests
```

Every pass ends with a `PART 1 DONE` or `PART 2 DONE` line. The logs from our own run are in `logs/`.

Pull requests are welcome, especially ones that make the verification faster or easier to read. The rigorous scripts are part of the proof, so changes to them need a clear explanation.
