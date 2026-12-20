# open-package-directory

Searchable package catalog with registry refresh and offline comparison.

**Developer preview · MIT**

Open index.html offline. Edit packages.json and rebuild with Python 3. Run `python3 catalog.py --refresh` for npm, PyPI and pub.dev version lookups. The Monday job uploads a preview artifact for review. Failed requests retain local cached values and return a nonzero exit. Other sources are manual. No license, maintenance or advisory assessment is implied.

## Check locally

```sh
python3 -m unittest -v
python3 catalog.py
```

See [next steps](ROADMAP.md) and [contribution guidance](CONTRIBUTING.md).
