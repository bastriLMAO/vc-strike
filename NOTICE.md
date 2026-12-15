# Notices and Attribution

## Fork provenance

This repository is an English-localized fork of
[chu0119/vc-strike](https://github.com/chu0119/vc-strike).

Original VC-Strike work:

> Copyright © 2026 chu0119 and VC-Strike contributors.

English localization, English documentation, and publication-readiness changes
in this fork are maintained by
[bastriLMAO](https://github.com/bastriLMAO).

The original copyright notice and complete licence terms are preserved in
[LICENSE](LICENSE). The fork relationship and Git history provide additional
provenance for the original and modified work.

## Licence classification

The repository licence uses the MIT licence text plus an additional
**authorized-use-only restriction** that states it takes precedence when in
conflict with the preceding grant.

It is therefore a **custom source-available licence**, not the unmodified MIT
Licence and not an OSI-approved open-source licence. Do not describe this fork
as plain “MIT licensed.”

## Third-party research and references

The project documentation cites and was informed by publicly available
research, including:

- [ChinaRan0/CVE-2026-59310-POC](https://github.com/ChinaRan0/CVE-2026-59310-POC)
- [QUIRSO/QTR](https://github.com/QUIRSO/QTR)
- [Mobeta technical analysis](https://mobeta.fr/blog/vcenter-cve-2026-59309-cve-2026-59310/)
- [Broadcom VMSA-2026-0006](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/38017)
- [rsyslog GHSA-xmp9-244p-5ggv](https://github.com/rsyslog/rsyslog/security/advisories/GHSA-xmp9-244p-5ggv)
- RFC 5054 and Cyrus SASL SRP implementation material

A citation is not a licence grant. Material from an unlicensed third-party
repository must not be copied or redistributed without permission. Maintainers
should record provenance and applicable licence terms before incorporating
third-party code, substantial text, rules, images, or other copyrightable
material.

The current fork does not claim ownership of the referenced research,
vulnerability identifiers, vendor advisories, product names, or third-party
trademarks.

## Trademarks and non-affiliation

This is an independent community fork. It is not affiliated with, sponsored by,
approved by, or endorsed by Broadcom, VMware, MITRE, the CVE Program, CNVD, or
the authors of the referenced research.

VMware, vCenter, vSphere, ESXi, Broadcom, and related names and marks are the
property of their respective owners. Their use here is descriptive and does
not imply affiliation or endorsement.

## Publication and release checklist

Before publishing a source or binary release:

1. Preserve `LICENSE` and this `NOTICE.md`.
2. State the exact source commit used for the build.
3. Include SHA-256 checksums for distributed artifacts.
4. Ensure runtime files, credentials, targets, reports, exports, and local paths
   are not committed or packaged.
5. Verify the provenance and licence of every third-party component.
6. Re-check vendor advisory links, CVE status, affected versions, fixed
   versions, and CVSS claims.
7. Mark independent research claims as such when they are not vendor-confirmed.
8. Include the written-authorization warning and non-affiliation disclaimer.
9. Assess applicable export-control, sanctions, computer-misuse, privacy, and
   vulnerability-disclosure requirements in the publisher’s jurisdiction.
10. Obtain qualified legal advice where legal certainty is required.

## No legal advice

This notice documents project provenance and intended publication practices. It
does not constitute legal advice or guarantee compliance in any jurisdiction.
