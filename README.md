# VC-Strike

<div align="center">

### Authorized VMware vCenter Security Assessment Suite

**CVE-2026-59310** unauthenticated root RCE · **CVE-2026-59309** SRP authentication bypass

[![Release](https://img.shields.io/github/v/release/bastriLMAO/vc-strike?label=Fork%20Release&color=2563eb&style=flat-square)](https://github.com/bastriLMAO/vc-strike/releases)
[![CI](https://github.com/bastriLMAO/vc-strike/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/bastriLMAO/vc-strike/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776ab?style=flat-square)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078d4?style=flat-square)](https://github.com/chu0119/vc-strike)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-success?style=flat-square)](https://github.com/chu0119/vc-strike)
[![License](https://img.shields.io/badge/License-Custom%20Authorized--Use-yellow?style=flat-square)](LICENSE)

**GUI + CLI** · **Standard library only** · **Python 3.8+** · **Windows GUI**

[Interface](#interface) · [Architecture](#vulnerability-overview) · [Workflow](#assessment-workflow) · [Features](#features) · [Quick start](#quick-start) · [Documentation](#documentation)

</div>

> [!WARNING]
> **Use only for penetration tests, vulnerability validation, or defensive research covered by written authorization.**
> Unauthorized access to computer systems may be a criminal offence. The operator is responsible for ensuring that every action is permitted by the applicable rules of engagement and law.

> [!NOTE]
> This is an English-localized community fork of [chu0119/vc-strike](https://github.com/chu0119/vc-strike).
> Original work © 2026 chu0119 and contributors. See [NOTICE.md](NOTICE.md) for attribution,
> third-party provenance, licence classification, and trademark information.

## Overview

VC-Strike combines discovery, validation, evidence collection, cleanup, and defensive guidance for two VMware vCenter vulnerabilities:

- **CVE-2026-59310:** syslog path traversal leading to arbitrary root-owned file creation and root command execution.
- **CVE-2026-59309:** vmdird SASL SRP authentication bypass leading to SSO directory access.

The GUI has nine tabs and the CLI exposes the same core assessment functions. The tool deliberately excludes ransomware behavior, destructive bulk operations, stealth persistence, security-product evasion, and target log deletion.

### Typical authorized workflow

| Step | Operator action | Tool action | Result |
|---:|---|---|---|
| 1 | Enter one or more target addresses | Probe service ports, REST version, and advertised SASL mechanisms | Initial exposure assessment |
| 2 | Run non-destructive validation | Send a controlled RFC5424 write test | Evidence of root-owned file creation |
| 3 | Run an approved command-validation step | Create a one-time cron entry and retrieve output through VAMI | Root command-execution evidence |
| 4 | Validate SRP behavior | Perform the protocol exchange and test a read-only directory operation | Evidence of authentication-bypass exposure |
| 5 | Run the guided assessment | Chain discovery, evidence collection, controlled account creation, and verification | A verified assessment account and cleanup record |
| 6 | Collect inventory | Use the official vSphere REST API with an authorized account | Read-only scope and impact inventory |
| 7 | Generate cleanup | Build cleanup instructions from registered actions | Restoration checklist |

## Affected versions

The vulnerable components and configurations have existed across multiple vCenter generations. Vendor advisories should remain the authoritative source for supported release status.

| Branch | Affected range | Fixed release | Support |
|---|---|---|---|
| vCenter 9.1 | Earlier than 9.1.0.0300 | **9.1.0.0300** | Supported |
| vCenter 9.0 | Earlier than 9.0.2.0100 | **9.0.2.0100** (Build 25629525) | Supported |
| vCenter 8.0 U3 | Earlier than 8.0 U3k | **8.0 U3k** | Supported |
| vCenter 8.0 U2 | Earlier than 8.0 U2f | **8.0 U2f** | Supported |
| vCenter 8.0 initial/U1 | All | Upgrade to 8.0 U3k or later | Supported |
| vCenter 7.0 | Consult vendor guidance | Contact Broadcom | Extended support |
| vCenter 6.x | Reported as affected | No vendor patch; EOL | Network mitigation only |

Embedded vCenter components in VCF, vSphere Foundation, and Telco Cloud may also require review.

Vendor advisory: [VMSA-2026-0006.1](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/38017)

## Interface

| Tab | Purpose |
|---|---|
| **1 Targets & Discovery** | Target list, batch discovery, CSV export, context actions |
| **2 CVE-2026-59310** | Non-destructive write validation, approved command validation, evidence retrieval |
| **3 CVE-2026-59309** | SRP discovery, authentication validation, directory review, assessment-account operations |
| **4 Sessions** | Multi-session listener and interactive terminal |
| **5 Post-assessment** | Controlled evidence collection and credential capture |
| **6 Cleanup** | Automatic action registration and cleanup-plan generation |
| **7 Detection & Hardening** | Defender checks, IOCs, and mitigations |
| **8 Guided Assessment** | End-to-end authorized workflow and report export |
| **9 vSphere Inventory** | Read-only VM inventory, guarded single-VM actions, OVA export |

Screenshots are stored under [screenshots/](screenshots/).

## Vulnerability overview

### CVE-2026-59310 — syslog path traversal to root RCE

The affected vCenter syslog configuration places untrusted RFC5424 fields in dynamic output paths. An overly broad selector can accept a crafted APP-NAME value, while unescaped newline characters can influence the written file structure. A controlled assessment can demonstrate root-owned file creation; a cron entry can then demonstrate root command execution.

The fixed configuration applies path sanitization such as `secpath-replace` and appropriate `securepath` behavior.

See [Vulnerability analysis](docs/vulnerability-analysis.md) for the protocol and configuration details.

### CVE-2026-59309 — vmdird SRP authentication bypass

The affected Cyrus SASL SRP implementation does not reject a client public value where `A mod N == 0`, as required by RFC 5054. A client can therefore force the shared secret to a known value and construct acceptable proof material without knowing the password for an existing identity.

See [Vulnerability analysis](docs/vulnerability-analysis.md) for the protocol flow, security layer, and detection considerations.

## Assessment workflow

```text
Authorized target
  │
  ├─ Discovery: service exposure, REST version, SASL mechanisms
  │
  ├─ CVE-2026-59310 validation
  │    ├─ controlled root-owned file write
  │    ├─ one-time cron execution
  │    └─ command output through VAMI
  │
  ├─ Evidence collection
  │    ├─ platform and service information
  │    └─ machine-account and SSO-domain evidence
  │
  ├─ CVE-2026-59309 validation
  │    ├─ SRP exchange
  │    └─ controlled directory read/write validation
  │
  ├─ Optional assessment account and read-only inventory
  │
  └─ Cleanup plan, logs, and report
```

## Features

| Module | Description |
|---|---|
| Discovery | TCP service checks, REST version lookup, LDAP rootDSE and SASL review |
| 59310 validation | RFC5424 message construction, controlled file-write validation, one-time cron execution, VAMI output retrieval |
| 59309 validation | SRP protocol exchange, directory search, controlled account operations |
| Guided assessment | Chained discovery, evidence collection, account verification, optional inventory, report generation |
| Sessions | Multi-port listeners, session table, interactive terminal, audited transfer support |
| Post-assessment | System, network, service, scheduled-task, and IOC collection |
| Cleanup | Per-action registration, cleanup generation, controlled artifact removal |
| Detection | Defender commands, IOCs, version checks, and mitigation guidance |
| vSphere inventory | Official REST API inventory and guarded single-VM administrative operations |

## Quick start

```bash
git clone https://github.com/bastriLMAO/vc-strike.git
cd vc-strike

python -m vcstrike selftest
python vc-strike.py
python -m vcstrike --help
```

Requirements:

- Python 3.8 or later
- No third-party Python dependencies
- Tkinter for the GUI
- Written authorization for every target

### Common CLI entry points

```bash
# Discovery
python -m vcstrike scan 10.0.0.1 --out results.csv

# Controlled CVE-2026-59310 validation
python -m vcstrike check59310 10.0.0.1

# CVE-2026-59309 discovery
python -m vcstrike check59309 10.0.0.1

# Guided assessment
python -m vcstrike chain 10.0.0.1

# Read-only vSphere inventory with an authorized account
python -m vcstrike mgmt 10.0.0.1 --user 'user@vsphere.local' --pass '...'
```

For complete syntax and operational notes, read the [User guide](docs/user-guide.md).

## Keyboard shortcuts

| Key | Action |
|---|---|
| `F2` | Non-destructive write validation |
| `F3` | SRP mechanism discovery |
| `F4` | Start listener |
| `F5` | Batch discovery |
| `F6` | Generate cleanup plan |
| `F7` | Start guided assessment |
| `F9` | Sign in and refresh vSphere inventory |
| `Esc` | Request cancellation |
| `Ctrl+L` | Clear the GUI log |
| `Ctrl+S` | Save the GUI log |

## Logs and handling

Each run creates a log beside the executable or launcher:

```text
vc-strike-<gui|cli>-<timestamp>.log
```

Logs can include target information, assessment output, and credentials. Password arguments are masked where supported, but operators must review and sanitize logs before sharing or archiving them.

## Safety boundaries

VC-Strike intentionally does not implement:

- ESXi ransomware or destructive VM operations
- Bulk power or deletion actions
- Stealth persistence, autostart downloaders, or beacons
- Antivirus or EDR evasion
- Target log deletion

Single-VM administrative actions remain guarded by confirmation and audit logging.

## Packaging

```bash
pip install pyinstaller
python -m PyInstaller --noconfirm --clean --onefile --name VC-Strike vc-strike.py
python -m PyInstaller --noconfirm --clean --onefile --windowed --name VC-Strike-GUI vc-strike-gui.py
```

Validate release files with the published SHA-256 checksums. PyInstaller executables can trigger generic antivirus heuristics; build from reviewed source when assurance is required.

## Documentation

- [User guide](docs/user-guide.md)
- [Detection and hardening](docs/detection-and-hardening.md)
- [Vulnerability analysis](docs/vulnerability-analysis.md)
- [CNVD submission template](docs/cnvd-submission-template.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Changelog](CHANGELOG.md)
- [Notices and attribution](NOTICE.md)

## Licence, attribution, and legal notice

This project is distributed under the custom terms in [LICENSE](LICENSE): the
MIT licence text plus an additional authorized-use-only restriction that takes
precedence in the event of conflict. It is not the unmodified MIT Licence and
should not be represented as OSI-approved open-source software.

This repository is an independent community fork and is not affiliated with,
sponsored by, approved by, or endorsed by Broadcom, VMware, MITRE, the CVE
Program, CNVD, or the authors of referenced research. Product and organization
names are used descriptively and remain the property of their respective
owners.

Read [NOTICE.md](NOTICE.md) before redistribution or publication of binary
releases. Operators remain responsible for legal compliance, written
authorization, rules of engagement, evidence handling, cleanup, and reporting.

## References

- [ChinaRan0/CVE-2026-59310-POC](https://github.com/ChinaRan0/CVE-2026-59310-POC)
- [QUIRSO/QTR incident-response artifacts](https://github.com/QUIRSO/QTR)
- [Mobeta technical analysis](https://mobeta.fr/blog/vcenter-cve-2026-59309-cve-2026-59310/)
- [Broadcom VMSA-2026-0006](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/38017)
- [rsyslog GHSA-xmp9-244p-5ggv](https://github.com/rsyslog/rsyslog/security/advisories/GHSA-xmp9-244p-5ggv)
