# Publication and Release Checklist

This checklist supports responsible publication; it is not legal advice.

## Source release

- [ ] `LICENSE` is unchanged from the upstream licence unless every relevant
      copyright holder has approved a change.
- [ ] `NOTICE.md` is included.
- [ ] README attribution identifies the upstream project and fork maintainer.
- [ ] The licence is described as custom source-available terms, not plain MIT
      or OSI-approved open source.
- [ ] The non-affiliation and trademark disclaimer is visible.
- [ ] Third-party code and substantial adapted material have a recorded source,
      copyright notice, and compatible licence or written permission.
- [ ] Runtime state, credentials, targets, local paths, customer information,
      reports, exports, and unsanitized images are absent.
- [ ] Advisory links, CVE status, affected versions, fixed releases, CVSS
      values, and research claims have been re-verified.
- [ ] Claims not confirmed by the vendor are labelled as independent research.
- [ ] Tests pass on supported Python versions.
- [ ] Documentation links and examples have been checked.

## Binary release

Complete all source-release checks, plus:

- [ ] Build from a documented source commit.
- [ ] Record the build environment and packaging command.
- [ ] Include `LICENSE`, `NOTICE.md`, the source URL, and source commit.
- [ ] Publish SHA-256 checksums.
- [ ] Scan the release archive for credentials and local paths.
- [ ] Test the packaged GUI in an isolated environment.
- [ ] State that generic packer heuristics can trigger antivirus alerts.
- [ ] Do not bundle runtime account or UI-state files.
- [ ] Confirm whether cryptographic or offensive-security software distribution
      triggers export-control, sanctions, or other requirements in the
      publisher's jurisdiction.

## Operational use

- [ ] Written authorization and rules of engagement exist.
- [ ] Targets, permitted actions, ports, dates, evidence collection, cleanup,
      and escalation contacts are defined.
- [ ] Minimum-impact validation is selected.
- [ ] Target-side changes are registered.
- [ ] Evidence is protected and retained according to the engagement plan.
- [ ] Credentials are rotated or removed.
- [ ] Assessment artifacts are removed and restoration is verified.
- [ ] Reports and logs are sanitized before sharing.

## When legal review is recommended

Seek qualified legal advice before:

- changing the custom licence;
- incorporating unlicensed third-party material;
- distributing compiled exploit binaries broadly;
- publishing novel vulnerability details without coordinated disclosure;
- exporting the software to sanctioned or restricted destinations;
- making vendor-impact or affected-version claims that may be disputed; or
- relying on the repository notices as a guarantee of legal compliance.
