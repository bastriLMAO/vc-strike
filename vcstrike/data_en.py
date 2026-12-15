"""English detection, hardening, and safety guidance for the GUI."""

DETECTION_TEXT_EN = """\
[VERSION CHECK]
    cat /etc/vmware-release
    cat /etc/applmgmt/appliance/version

    Fixed releases:
      9.1.0.0300
      9.0.2.0100 (Build 25629525)
      8.0 U3k
      8.0 U2f

[CHECK RSYSLOG TEMPLATES AND NEWLINE HANDLING]
    grep -nE '%(app-name|hostname)%' /etc/rsyslog.conf \\
      /usr/lib/vmware-visl-integration/config/vmware-syslog.conf.template
    grep -n 'EscapeControlCharactersOnReceive' /etc/rsyslog.conf

[INVESTIGATE CVE-2026-59310 ARTIFACTS]
    ls -la /etc/cron.d/
    grep -rl 'syslog.log' /etc/cron.d/ 2>/dev/null
    find / -name '*-syslog.log' \\
      -not -path '/var/log/vmware/*' \\
      -not -path '/storage/log/vmware/*' 2>/dev/null
    ls -la /opt/vmware/share/htdocs/
    grep -nE '(\\.\\./|/)' /var/log/vmware/messages | head

    Reported cron-name patterns:
      vmware-vpxd-stats-*
      vmware-perf-collect-*
      vmware-perf-sync-*

    Review statsreport for unexpected JSP files and investigate unexpected
    artifacts such as sso_domain.txt.

[INVESTIGATE CVE-2026-59309]
    Review SASL SRP binds whose A field begins with the RFC 5054 prime N.
    Audit unusual objects under cn=Users and changes to Administrators
    membership.

[MITIGATIONS WHEN IMMEDIATE PATCHING IS NOT POSSIBLE]
    1. Permit ports 514/1514 only from managed ESXi hosts and trusted log
       forwarders.
    2. Bind syslog input explicitly to pmrfc3164 where RFC5424 is unnecessary:
         parser(name="p3164" type="pmrfc3164")
         input(type="imudp" port="514" ruleset="all" parser="p3164")
    3. Enable securepath="normal" and secpath-drop="replace" for omfile.
    4. Set $EscapeControlCharactersOnReceive on.
    5. Replace broad startswith selectors with exact matching and source
       allowlists.
    6. Restrict ports 389/636/2020 to the management network.
    7. Upgrade to a vendor-fixed release as the long-term remediation.
"""

ABOUT_TEXT_EN = """\
VC-Strike is intended for authorized vCenter penetration testing,
vulnerability validation, and defensive research for CVE-2026-59310 and
CVE-2026-59309.

INTENTIONAL SAFETY BOUNDARIES
  - No ESXi ransomware or destructive virtual-machine operations
  - No stealth persistence, autostart downloader, or beacon
  - No antivirus or EDR evasion
  - No target log deletion

Use only with written authorization and within an approved rules of
engagement. Preserve evidence and clean up all assessment artifacts.
"""

REFERENCES_EN = [
    ("Upstream POC/EXP", "https://github.com/ChinaRan0/CVE-2026-59310-POC"),
    ("IR artifacts and IOCs", "https://github.com/QUIRSO/QTR"),
    ("Technical analysis (Mobeta)",
     "https://mobeta.fr/blog/vcenter-cve-2026-59309-cve-2026-59310/"),
    ("Broadcom advisory VMSA-2026-0006",
     "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/38017"),
    ("rsyslog GHSA-xmp9-244p-5ggv",
     "https://github.com/rsyslog/rsyslog/security/advisories/GHSA-xmp9-244p-5ggv"),
    ("vCenter 9.0.2.0100 release notes",
     "https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0100-release-notes.html"),
]
