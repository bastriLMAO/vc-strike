# Contributing

Thank you for your interest in VC-Strike.

## Before contributing

1. **Authorization context:** Issues or pull requests that change vulnerability-validation behavior must describe the authorized setting in which the change was developed, such as an owned laboratory, an authorized customer assessment, or defensive research. This is not required for unrelated bug fixes, documentation, localization, or UI improvements.
2. **Safety boundaries:** Contributions must not add ESXi destruction, ransomware-like actions, stealth persistence or beacons, security-product evasion, target log deletion, or destructive bulk operations.

## Development

```bash
git clone https://github.com/bastriLMAO/vc-strike.git
cd vc-strike

python -m vcstrike selftest
python -m unittest discover -s tests -v
python vc-strike.py
```

Project requirements:

- Python 3.8 or later
- Standard library only; discuss any proposed dependency in an issue first
- Preserve the FIPS-197 AES self-test and BER/SRP protocol tests
- Keep the GUI and CLI aligned when adding user-facing functionality
- Update the English documentation and cleanup guidance when behavior changes

Before modifying protocol code, review:

- `vcstrike/aes128.py`
- `vcstrike/srp59309.py`
- [Vulnerability analysis](docs/vulnerability-analysis.md)

## Branches and commits

Suggested branch names:

- `feat/<name>`
- `fix/<name>`
- `docs/<name>`

A pull request should include:

- Motivation and scope
- Security and compatibility impact
- Test output
- Description of the authorized validation environment when relevant
- Screenshots for visible GUI changes
- Cleanup considerations for new target-side artifacts

## Reporting a vulnerability in VC-Strike

Follow [SECURITY.md](SECURITY.md). Do not publish exploitable details about a vulnerability in the tool itself before maintainers have had an opportunity to respond.
