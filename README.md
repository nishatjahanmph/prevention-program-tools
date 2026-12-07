# Open tools for prevention program evaluation

Five small, free tools that help a public health program see whom it is missing while there is still time to act, and help frontline staff act on the answer. Each tool is one readable Python file with no dependencies, so it can run on a locked-down health department computer.

| Step | Tool | Question it answers |
|---|---|---|
| 1 | [phdd](https://github.com/nishatjahanmph/phdd) | What exactly are we measuring, and is the data clean enough to use? |
| 2 | [reachcheck](https://github.com/nishatjahanmph/reachcheck) | Which groups is the program reaching at a lower rate? |
| 3 | [dropoutwatch](https://github.com/nishatjahanmph/dropoutwatch) | Who is likely to miss the next visit, and which recorded factor goes with it? |
| 4 | [subgroupaudit](https://github.com/nishatjahanmph/subgroupaudit) | Does that prediction work equally well for every group? |
| 5 | [plaincard](https://github.com/nishatjahanmph/plaincard) | What should the outreach worker say and offer? |

The tools work together but each stands alone and is released as its own repository.

## Try the whole chain

Download the five repositories into one folder, put `make_synthetic_data.py` from this repository beside them, then:

```
python make_synthetic_data.py

cd phdd
python phdd.py validate examples/visits.dictionary.json examples/visits.csv

cd ../reachcheck
python reachcheck.py examples/groups.csv

cd ../dropoutwatch
python dropoutwatch.py fit examples/visits.csv --outcome missed_next --ignore client_id,visit_date,language --model model.json
python dropoutwatch.py score examples/visits.csv --model model.json -o scored.csv

cd ../subgroupaudit
python subgroupaudit.py ../dropoutwatch/scored.csv --outcome missed_next --score risk --group language --threshold 0.3

cd ../plaincard
python plaincard.py cards ../dropoutwatch/scored.csv --id client_id --limit 5
```

Each repository also ships its own example files, so every tool can be tried on its own without this step.

## Status

Version 0.1.0. All example data are synthetic, produced by `make_synthetic_data.py` with a fixed seed; no real person, clinic or program is represented. The tools have been tested on synthetic data only and have not yet been used by a program. They are decision support for program staff and must not be used to delay, deny or reduce anyone's care.

## Author

Nishat Jahan, MPH — https://nishatjahanmph.github.io

## License

MIT.
