# CNVD Submission Template

> Submission workflow: sign in to <https://www.cnvd.org.cn>, open the incident-submission form, and copy the applicable fields below. The CVE identifiers already exist, so this template describes supplemental affected-version findings rather than claiming discovery of a new vulnerability.

## 1. Suggested title

VMware vCenter Server 6.x and earlier releases are affected by CVE-2026-59309 and CVE-2026-59310 outside the version range listed in VMSA-2026-0006, with no vendor patch for EOL releases

## 2. Classification

| Field | Suggested value |
|---|---|
| CVE-2026-59310 | CWE-22 path traversal leading to arbitrary root-owned file creation and remote code execution |
| CVE-2026-59309 | CWE-287 authentication bypass leading to LDAP/SSO directory access |
| Severity | Critical; CVSS 3.1 score reported as 9.8 |
| Originality | Supplemental affected-version finding for existing CVEs |

## 3. Products and versions

| Product | Reported affected range | Patch status |
|---|---|---|
| VMware vCenter Server Appliance 6.0.x | All tested/reported releases | No patch; EOL |
| VMware vCenter Server Appliance 6.5.x | All tested/reported releases | No patch; EOL |
| VMware vCenter Server Appliance 6.7.x | All tested/reported releases | No patch; EOL |
| VMware vCenter Server 7.0.x | Confirm against current vendor guidance | Contact Broadcom |
| VMware vCenter Server 8.0.x | Earlier than applicable U3k/U2f fix | VMSA-2026-0006.1 |
| VMware vCenter Server 9.0.x | Earlier than 9.0.2.0100 | VMSA-2026-0006.1 |
| VMware vCenter Server 9.1.x | Earlier than 9.1.0.0300 | VMSA-2026-0006.1 |

The supplemental claim is that the underlying rsyslog path-template configuration and bundled SASL SRP implementation were present in EOL vCenter 6.x appliances, including systems based on older Photon OS releases. Preserve laboratory evidence showing the exact build and configuration.

## 4. Vulnerability description

### CVE-2026-59310

The vCenter rsyslog configuration places RFC5424 APP-NAME or HOSTNAME data into a dynamic log path without adequate sanitization. A crafted field containing traversal components can escape the intended log directory. Permissive newline handling can then influence the structure of the written file.

When the resulting root-owned file is placed beneath `/etc/cron.d/` and contains an authorized validation job, cron can execute the command as root. The network path can be reachable without prior credentials.

Suggested CVSS 3.1 vector:

```text
CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
```

### CVE-2026-59309

VMware Directory Service uses a Cyrus SASL SRP implementation for LDAP SASL bind. The affected implementation does not reject a client public value satisfying `A mod N == 0`, as required by RFC 5054.

Submitting `A=N` forces the shared secret to zero and the derived key to a predictable value. The client can calculate acceptable proof material without knowing the password for an existing identity. On affected systems, the result can be SSO directory access with that identity's effective privileges.

## 5. Safe reproduction evidence

Use an isolated, owned laboratory appliance matching the reported EOL build. Do not test internet-facing or third-party systems.

### CVE-2026-59310

1. Record the exact vCenter build and hashes of relevant rsyslog configuration files.
2. Send a controlled RFC5424 message that targets a harmless file under `/tmp/`.
3. Verify that the expected root-owned marker file appears.
4. Record the file metadata and content.
5. Remove the marker and capture the cleanup evidence.

Do not use a destructive command. If command-execution evidence is required, use an innocuous operation such as creating a second marker file and obtain prior written approval.

### CVE-2026-59309

1. Record the exact vCenter build and reachable LDAP/vmdird port.
2. Start an SRP bind with a known built-in identity string.
3. Record the server challenge values.
4. Submit a controlled client public value `A=N`.
5. Record whether the server rejects the value or completes the bind.
6. If the bind succeeds, use a minimum-impact, read-only directory operation as proof.
7. Do not create or modify accounts unless the validation plan expressly requires it.

Reference implementation: <https://github.com/bastriLMAO/vc-strike>

## 6. Patch status and mitigations

| Release family | Status |
|---|---|
| 7.0–9.1 | Apply the release specified in VMSA-2026-0006.1 or later vendor guidance |
| 6.0 / 6.5 / 6.7 | No vendor patch expected because the releases are EOL |

Temporary mitigations:

1. Restrict syslog ports 514/1514 to managed ESXi hosts and approved forwarders.
2. Bind syslog input to pmrfc3164 where RFC5424 is not required.
3. Configure omfile path sanitization using `securepath="normal"` and `secpath-drop="replace"`.
4. Enable `$EscapeControlCharactersOnReceive on`.
5. Restrict LDAP/vmdird ports 389/636/2020 to the management network.
6. Monitor for unexpected `*-syslog.log` files, cron entries, SSO objects, and Administrators-group changes.

## 7. References

| Item | URL |
|---|---|
| Broadcom VMSA-2026-0006.1 | <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/38017> |
| GHSA-v2gp-49gj-2c9f | <https://github.com/advisories/GHSA-v2gp-49gj-2c9f> |
| GHSA-fcv2-9hgc-5mgq | <https://github.com/advisories/GHSA-fcv2-9hgc-5mgq> |
| rsyslog GHSA-xmp9-244p-5ggv | <https://github.com/rsyslog/rsyslog/security/advisories/GHSA-xmp9-244p-5ggv> |
| Reference implementation | <https://github.com/bastriLMAO/vc-strike> |

## 8. Reporter information

- Discovery or validation date: [enter date]
- Submission date: [enter date]
- Reporter: [enter CNVD account/contact information]
- Organization: [optional]
- Test environment: [exact vCenter build and laboratory ownership]
- Evidence archive: [hashes and internal reference]
