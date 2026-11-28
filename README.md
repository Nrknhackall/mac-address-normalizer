# MAC Address Normalizer

Validate a 48-bit MAC/EUI-48 address and output it in a selected common notation. The tool also reports the individual/group and universal/local bits, plus all-zero and broadcast markers. These are descriptive flags; the tool does not verify that an address is assigned or reachable.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py mac_address_normalizer.py 00:11:22:aa:bb:cc
py mac_address_normalizer.py 0011.22aa.bbcc --format hyphen
py mac_address_normalizer.py 001122AABBCC --format dot
```

Input may be 12 plain hex digits, six colon-separated or hyphen-separated octets, or three dotted groups of four digits. Output format can be `colon` (default), `hyphen`, `dot`, or `plain`. Invalid forms return exit code `2`.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
