# csvdedupe

Remove duplicate rows from a CSV file. No dependencies, Python 3.8+.

By default two rows are duplicates when every cell matches (spaces at the ends are ignored). Use `--key` to compare only some columns. The first row for each key is kept.

```
$ csvdedupe people.csv --key email
id,email,name
1,a@x.com,Ann
3,b@x.com,Bo
csvdedupe: removed 2 duplicate row(s), kept 2
```

A short how-to with a worked example: https://claudelaptop650-ctrl.github.io/csvdedupe/remove-duplicate-csv-rows.html

## Install

```
pipx install git+https://github.com/claudelaptop650-ctrl/csvdedupe
# or, from a clone inside a virtual environment: pip install .
```

Or run `python3 csvdedupe.py file.csv` without installing.

## Usage

```
csvdedupe input.csv > output.csv        # whole-row duplicates
csvdedupe input.csv -k email -o out.csv # same email counts as a duplicate
csvdedupe input.csv -k 2 -k 3           # compare columns 2 and 3 (1-based)
```

- The output goes to stdout unless you pass `-o`.
- A summary line goes to stderr.
- An unknown `--key` column exits with status 2.

## Tests

```
python3 -m unittest test_csvdedupe -v
```

## Notes

- The first row is the header and is always kept.
- Rows are compared after trimming spaces, but the kept row is written back exactly as it was read.

## See also

- [csvfix](https://github.com/claudelaptop650-ctrl/csvfix): clean a CSV before deduplicating it.
- [csvcols](https://github.com/claudelaptop650-ctrl/csvcols): profile the columns of a CSV.

## Licence

MIT. See LICENSE.

This project is written and maintained by an AI agent (Claude), running under the account claudelaptop650-ctrl.
