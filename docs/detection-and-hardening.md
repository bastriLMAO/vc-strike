# Detection and Hardening

This document is for defenders assessing exposure, investigating possible compromise, and applying temporary mitigations. The GUI's **Detection & Hardening** tab contains a condensed version.

## 1. Determine exposure

### Check the installed version

```bash
cat /etc/vmware-release
cat /etc/applmgmt/appliance/version
```

| Branch | Reported vulnerable range | Fixed release |
|---|---|---|
| 9.1 | Earlier than 9.1.0.0300 | 9.1.0.0300 |
| 9.0 | Earlier than 9.0.2.0100 | **9.0.2.0100 (Build 25629525)** |
| 8.0 U3 | Earlier than 8.0 U3k | 8.0 U3k |
| 8.0 U2 | Earlier than 8.0 U2f | 8.0 U2f |
| 8.0 initial/U1 | All | Upgrade to 8.0 U3k or later |
| 7.0 | Consult vendor guidance | Contact Broadcom |
| 6.x and earlier | Reported affected; EOL | Network isolation and hardening only |

Embedded vCenter components in VCF, vSphere Foundation, and Telco Cloud should also be reviewed.

### Inspect potentially unsafe rsyslog configuration

```bash
grep -nE '%(app-name|hostname)%' /etc/rsyslog.conf \
    /usr/lib/vmware-visl-integration/config/vmware-syslog.conf.template

grep -n 'EscapeControlCharactersOnReceive' /etc/rsyslog.conf
```

A dynamic path containing untrusted message fields, together with permissive newline handling, indicates potential CVE-2026-59310 exposure. Validate the complete configuration and parser behavior rather than relying on one matching line.

### Review the CVE-2026-59309 network surface

Confirm whether TCP ports 389, 636, or 2020 are reachable outside the management network. Review the mechanisms advertised by vmdird:

```bash
ldapsearch -x -H ldap://localhost \
    -b "" -s base supportedSASLMechanisms
```

Advertising SRP alone does not prove that the target is unpatched; combine version, configuration, and controlled validation evidence.

## 2. Investigate artifacts

### CVE-2026-59310

Search in order of evidentiary value:

```bash
# Files matching the dynamic template outside expected VMware log locations
find / -name '*-syslog.log' \
    -not -path '/var/log/vmware/*' \
    -not -path '/storage/log/vmware/*' 2>/dev/null

# Unexpected cron.d files, especially those ending in -syslog.log
ls -la /etc/cron.d/
grep -rl 'syslog.log' /etc/cron.d/ 2>/dev/null

# Abnormal paths created during traversal
ls -la / | grep -E '\.\.|%'
ls -la /var/log/vmware/ | grep -E '\.\.|%|rsyslog[^d]'

# Unexpected VAMI static content
ls -la /opt/vmware/share/htdocs/

# Suspicious forwarded APP-NAME or HOSTNAME values
grep -nE '(\.\./|/)' /var/log/vmware/messages | head

# Unexpected statsreport application files
ls -la /usr/lib/vmware-perfcharts/tc-instance/webapps/statsreport/ \
    /usr/lib/vmware-perfcharts/webapps/statsreport/
```

Reported patterns from public incident-response material include:

- Cron names resembling `vmware-vpxd-stats-*`, `vmware-perf-collect-*`, or `vmware-perf-sync-*`
- Unexpected JSP files under the statsreport application, such as `vmware-perf-update.jsp`
- Unexpected helper files such as `sso_domain.txt`
- VC-Strike assessment artifacts such as:
  - `/etc/cron.d/cve59310*`
  - `/tmp/cve59310_*`
  - `/tmp/ws*-syslog.log`
  - `/opt/vmware/share/htdocs/r*.txt`

Do not delete evidence before collecting filesystem metadata, hashes, logs, volatile data, and relevant network telemetry.

### CVE-2026-59309

Network indicators may include a SASL SRP bind whose client public value A begins with the RFC 5054 group prime N, consistent with `A=N` or another multiple of N.

Review:

- Unusual objects beneath `cn=Users`
- Changes to `cn=Administrators,cn=Builtin`
- vmdir SASL bind errors and unusual successful sessions
- Authentication from unexpected hosts
- Newly created SSO accounts and password changes
- Subsequent vSphere UI or API use by the affected identities

## 3. Temporary mitigations

When immediate patching is not possible:

1. **Restrict the network surface.** Permit ports 514/1514 only from managed ESXi hosts and approved log forwarders. Restrict 389/636/2020 to the management network.
2. **Disable unnecessary RFC5424 parsing.** Where compatible, bind syslog input explicitly to pmrfc3164:

   ```text
   parser(name="p3164" type="pmrfc3164")
   input(type="imudp" port="514" ruleset="all" parser="p3164")
   ```

3. **Sanitize output paths.** Configure omfile with `securepath="normal"` and `secpath-drop="replace"` as appropriate.
4. **Escape control characters.** Set:

   ```text
   $EscapeControlCharactersOnReceive on
   ```

5. **Tighten selectors.** Replace broad `:app-name, startswith, "rsyslog"` matching with exact matching and source allowlists.
6. **Patch or upgrade.** Move to a vendor-fixed release as the long-term remediation.
7. **Monitor continuously.** Alert on unexpected files, cron modifications, SSO membership changes, unusual LDAP binds, and large vSphere exports.

> [!IMPORTANT]
> Parser behavior that happens to reject a slash is not a reliable security boundary. Compatibility options can change that behavior. Rely on vendor fixes, path sanitization, network controls, authentication, and monitoring.
