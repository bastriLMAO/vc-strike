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

## Contribution licence and provenance

By submitting a contribution, you represent that:

- you created the contribution or otherwise have the legal right to submit it;
- the contribution does not knowingly include confidential customer data,
  credentials, proprietary code, or material copied from an unlicensed source;
- you agree that the contribution may be distributed under the complete custom
  terms in [LICENSE](LICENSE), including its authorized-use restriction; and
- you have identified any third-party code or substantial adapted material and
  supplied its source, copyright notice, and licence.

Do not paste code from public repositories merely because it is publicly
visible. Public availability is not a licence grant. Add material attribution
to [NOTICE.md](NOTICE.md) when required.

Never commit `vc-strike-accounts.json`, `vc-strike-ui.json`, real target
addresses, customer names, credentials, exported VMs, assessment reports, or
unsanitized screenshots.
