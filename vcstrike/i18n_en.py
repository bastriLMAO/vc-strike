"""English presentation-layer localization for the VC-Strike Tk interface.

Only user-facing text is translated. Target values, commands, protocol data,
credentials, and security-operation logic are passed through unchanged.
"""
from __future__ import annotations

import re

# Longest phrases are applied first. Placeholders and technical identifiers are
# intentionally preserved so logs remain useful during an authorized assessment.
_REPLACEMENTS = {
    "VC-Strike — vCenter CVE-2026-59309/59310 授权测试套件": "VC-Strike — Authorized vCenter CVE-2026-59309/59310 Assessment Suite",
    "本工具仅用于授权渗透测试 / 漏洞验证。": "This tool is only for authorized penetration testing and vulnerability validation.",
    "推荐流程：①指纹 → ②/③利用 → ⑤后渗透 → ⑥清理。": "Recommended workflow: 1 Discovery → 2/3 Validation → 5 Post-assessment → 6 Cleanup.",
    "全程运行日志": "Session log",
    "测试完成后可直接把该文件回传做二次修复": "review this file after the assessment",
    "CVE-2026-59309 (SRP 认证绕过)": "CVE-2026-59309 (SRP authentication bypass)",
    "CVE-2026-59310 (syslog→root RCE)": "CVE-2026-59310 (syslog → root RCE)",
    "仅限授权测试": "AUTHORIZED TESTING ONLY",
    "① 目标与指纹": "1 Targets & Discovery",
    "② CVE-2026-59310 利用": "2 CVE-2026-59310",
    "③ CVE-2026-59309 利用": "3 CVE-2026-59309",
    "④ C2 / 反弹 Shell": "4 Sessions",
    "⑤ 后渗透": "5 Post-assessment",
    "⑥ 清理中心": "6 Cleanup",
    "⑦ 检测与加固": "7 Detection & Hardening",
    "⑧ 一键打通": "8 Guided Assessment",
    "⑨ vSphere 管理": "9 vSphere Inventory",
    "批量指纹 = 仅探测，不利用。": "Batch discovery performs identification only; it does not exploit targets.",
    "双击行 → 设为全局当前目标。": "Double-click a row to select it as the current target.",
    "UDP/514 无法被动探测，59310 的确认请用 ② 页“非破坏写入验证”。": "UDP/514 cannot be passively confirmed. Use the non-destructive validation on tab 2 when authorized.",
    "非破坏写入验证（写 /tmp 标记）": "Non-destructive validation (write /tmp marker)",
    "发送后需在目标上 ls 确认（UDP 无回包，写入验证即最强探测）。": "Confirm the marker with ls on the target; UDP does not return a response.",
    "一键取证（RCE：系统信息 + 机器账户 + SSO 域名）": "Collect assessment evidence (system, machine account, SSO domain)",
    "任意文件写 (root)": "Authorized file-write validation (root)",
    "目标路径(自动追加 -syslog.log):": "Target path (-syslog.log is appended):",
    "写入向量: APP-NAME（默认）或 HOSTNAME": "Write vector: APP-NAME (default) or HOSTNAME",
    "执行并取回输出（VAMI）": "Run and retrieve output (VAMI)",
    "仅植入（输出到 /tmp）": "Stage only (output to /tmp)",
    "RCE — root 命令执行": "RCE — root command validation",
    "RCE 输出将显示在此处": "RCE output appears here",
    "执行「执行并取回输出」后回显": "select Run and retrieve output",
    "反弹 Shell / C2": "Callback session",
    "植入 + 去 ④ 页监听": "Stage callback and open tab 4",
    "JSP WebShell 植入（perfcharts statsreport）": "JSP assessment endpoint (perfcharts statsreport)",
    "植入 WebShell": "Deploy assessment endpoint",
    "访问: https://<目标>": "Open: https://<target>",
    "如需认证，配合 ③ 页账户或已提取凭据": "use an authorized account from tab 3 if authentication is required",
    "探测 / 快速动作": "Discovery / quick actions",
    "探测与绕过": "Discovery and validation",
    "SRP 机制探测（匿名 rootDSE）": "Detect SRP mechanism (anonymous rootDSE)",
    "执行认证绕过（A=N → 伪造 M1）": "Validate authentication bypass (A=N → forged M1)",
    "一键评估（探测 → 绕过 → 枚举用户/管理员组）": "Guided assessment (detect → validate → enumerate)",
    "SSO 目录信息收集": "SSO directory assessment",
    "枚举用户 (cn=Users)": "List users (cn=Users)",
    "查看管理员组成员": "View Administrators members",
    "账户操作（授权测试）": "Account operations (authorized testing)",
    "命名伪装为 vCenter 解决方案用户": "Use a vCenter-style assessment username",
    "创建 SSO 管理员（加入 Administrators）": "Create assessment SSO administrator",
    "重置该账户密码（ldapmodify replace）": "Reset account password (ldapmodify replace)",
    "删除该 DN（ldapdelete）": "Delete this DN (ldapdelete)",
    "LDAP 查询控制台": "LDAP query console",
    "原理：libsrp 未校验": "Mechanism: libsrp does not validate",
    "目标已修复": "the target is patched",
    "多会话监听 / 交互终端": "Session listener / interactive terminal",
    "监听地址": "Listen address",
    "启动监听": "Start listener",
    "停止监听": "Stop listener",
    "活动会话": "Active sessions",
    "接管会话": "Select session",
    "关闭会话": "Close session",
    "上传文件": "Upload file",
    "下载文件": "Download file",
    "交互终端": "Interactive terminal",
    "经 CVE-2026-59310 RCE（VAMI 回显）执行": "Run through authorized CVE-2026-59310 validation (VAMI output)",
    "传输参数取自 ② 页（syslog 端口/协议/VAMI 端口）": "Transport settings are taken from tab 2.",
    "自定义命令（单行，输出经 VAMI 回显取回）": "Custom single-line command (output retrieved through VAMI)",
    "输出 / 已收集凭据": "Output / collected credentials",
    "已收集凭据": "Collected credentials",
    "复制全部": "Copy all",
    "命令输出": "Command output",
    "机器账户可用于直连 LDAPS 做任意 LDAP 操作，或作为横向凭据。": "Machine-account credentials may permit LDAP access; handle them as sensitive evidence.",
    "安全边界：不含 ESXi 破坏/勒索与隐蔽持久化功能": "Safety boundary: no ESXi destruction, ransomware, or stealth persistence",
    "交付账户（新建管理员）": "Assessment account",
    "路径开关": "Assessment paths",
    "路径 A：59310 RCE → 机器账户接管（首选）": "Path A: 59310 validation → machine-account access (preferred)",
    "路径 B：59309 SRP 绕过（A 失败时降级）": "Path B: 59309 SRP validation (fallback)",
    "交付后自动盘点（vSphere REST 只读清单）": "Collect read-only vSphere inventory after validation",
    "SSO 域名自动从机器账户 DN 推导；59310 传输参数取自 ② 页。": "The SSO domain is derived from the machine-account DN; transport settings come from tab 2.",
    "账号库（持久化 · 多机共用同一账户）": "Saved assessment accounts",
    "用作交付账户": "Use selected account",
    "删除选中": "Delete selected",
    "开始一键打通": "Start guided assessment",
    "导出测试报告（Markdown）": "Export assessment report (Markdown)",
    "交付卡片": "Assessment result",
    "尚未执行": "Not yet run",
    "填入目标 IP 后点击「开始一键打通」。": "Enter a target IP and select Start guided assessment.",
    "典型耗时 2-4 分钟（crond 分钟粒度，2-3 次 RCE）。": "Typical duration: 2–4 minutes.",
    "完成后此处显示可登录 /ui 的管理员账户。": "The verified assessment account will appear here.",
    "安全边界：交付账户即终点，不做后续动作与持久化。": "Safety boundary: stop after account verification; do not establish persistence.",
    "账户（交付的 SSO 管理员或其它有效账户）": "Account (authorized SSO administrator or another valid account)",
    "虚拟机清单（只读）": "Virtual-machine inventory (read-only)",
    "只读检查": "Read-only checks",
    "VM 详情": "VM details",
    "磁盘清单": "Disk inventory",
    "快照清单": "Snapshot inventory",
    "数据存储容量": "Datastore capacity",
    "电源操作（单台 · 写操作 · 全程审计）": "Power operation (single VM, audited write)",
    "输入 VM-ID 确认": "Confirm with VM-ID",
    "执行电源操作（需输入与 VM-ID 完全一致的标识）": "Execute power operation (exact VM-ID required)",
    "护栏：仅单台、需输入完整 VM-ID 确认、动作全程入日志": "Safeguards: one VM only, exact VM-ID confirmation, and complete audit logging.",
    "不做批量操作。授权报告注明影响即可，请在 RoE 允许范围内使用。": "No bulk operations. Use only within the approved rules of engagement.",
    "导出 VM（OVF/OVA，单台，经本机 ovftool）": "Export VM (single OVF/OVA through local ovftool)",
    "取选中 VM 名称": "Use selected VM name",
    "开始导出（耗时与磁盘成正比）": "Start export",
    "导出走 VMware 官方 ovftool（需本机已安装，自动检测）": "Export uses VMware's official ovftool, which must be installed locally.",
    "经 443 拉取到本机；仅单台，全程审计。": "Data is retrieved over 443; one VM only with full audit logging.",
    "每个利用动作发生时自动登记到此页": "Assessment actions are registered here automatically",
    "本会话已登记动作": "Registered session actions",
    "生成清理方案": "Generate cleanup plan",
    "复制到剪贴板": "Copy to clipboard",
    "一键清除目标残留（经 RCE）": "Remove registered assessment artifacts",
    "尚无清理方案": "No cleanup plan has been generated.",
    "点击上方「生成清理方案」后，此处显示本次会话的清理步骤清单。": "Select Generate cleanup plan to display the session cleanup steps.",
    "写入验证 / RCE / WebShell / 账户操作等动作发生时会自动登记。": "Validation, RCE, endpoint, and account actions are recorded automatically.",
    "防御侧自查 / 排查 / 缓解 —— 来自公开 POC 仓库与 QTR IR 案例": "Defender checks, investigation, and mitigations from public research and incident-response material",
    "参考链接": "References",
    "打开日志目录": "Open log folder",
    "保存": "Save",
    "清空": "Clear",
    "日志": "Log",
    "目标": "Target",
    "添加": "Add",
    "导入": "Import",
    "删除": "Delete",
    "设为当前": "Set current",
    "批量指纹": "Batch discovery",
    "导出 CSV": "Export CSV",
    "代理": "Proxy",
    "可选": "optional",
    "主机": "Host",
    "API 版本": "API version",
    "SASL 机制": "SASL mechanisms",
    "命名上下文": "Naming contexts",
    "结论": "Assessment",
    "参数": "Settings",
    "端口": "Port",
    "协议": "Protocol",
    "标识": "Identifier",
    "内容": "Content",
    "预览报文": "Preview packet",
    "发送写入": "Send validation write",
    "方式": "Method",
    "名称": "Name",
    "身份(须存在)": "Identity (must exist)",
    "安全层": "Security layer",
    "关键属性": "Key attributes",
    "新管理员": "New administrator",
    "用户名": "Username",
    "密码": "Password",
    "新密码": "New password",
    "删除 DN": "Delete DN",
    "重置 DN": "Reset DN",
    "说明": "Explanation",
    "范围": "Scope",
    "过滤器": "Filter",
    "查询": "Query",
    "来源": "Source",
    "凭据": "Credential",
    "执行": "Run",
    "刷新": "Refresh",
    "流程": "Workflow",
    "账户": "Account",
    "登录": "Sign in",
    "电源": "Power",
    "内存MiB": "Memory MiB",
    "动作": "Action",
    "浏览": "Browse",
    "导出到": "Export to",
    "输出": "Output",
    "时间": "Time",
    "详情": "Details",
    "就绪": "Ready",
    "执行中": "Running",
    "取消": "Cancel",
    "提示": "Information",
    "二次确认": "Confirm operation",
    "需要关机": "Shutdown required",
    "未找到 ovftool": "ovftool not found",
    "确认导出": "Confirm export",
    "报文预览": "Packet preview",
    "文本": "Text files",
    "所有": "All files",
    "需要目标": "A target is required.",
    "先添加目标": "Add at least one target first.",
    "无结果可导出": "There are no results to export.",
    "端口需为数字": "The port must be numeric.",
    "命令不能包含换行": "The command must be a single line.",
    "已复制": "Copied",
    "已保存": "Saved",
    "已导出": "Exported",
    "完成": "Completed",
    "失败": "Failed",
    "异常": "Error",
    "开始": "Started",
    "中止": "Stopped",
    "当前目标": "Current target",
    "正在": "",
    "请等待": "Please wait",
    "需要": "Required: ",
    "尚无": "None",
    "空结果": "No results",
    "无": "none",
}

# Dynamic fragments used frequently in log and dialog messages.
_REPLACEMENTS.update({
    "已添加": "Added",
    "个目标": "targets",
    "目标列表已导入": "Imported target list:",
    "批量指纹开始": "Batch discovery started:",
    "批量指纹完成": "Batch discovery completed",
    "探测异常": "Discovery error",
    "指纹结果": "Discovery results",
    "已发送": "Sent",
    "预期目标生成 root 文件": "Expected root-owned file on target",
    "目标上验证": "Verify on target",
    "写入验证": "Write validation",
    "任意写": "File-write validation",
    "命令输出已取回": "Command output retrieved",
    "字节": "bytes",
    "已植入": "Staged",
    "等待 crond 执行后生效": "Waiting for crond to run",
    "一键取证": "Evidence collection",
    "探测失败": "Discovery failed",
    "连接失败": "Connection failed",
    "后续查询失败": "Follow-up query failed",
    "枚举到": "Enumerated",
    "个用户对象": "user objects",
    "管理员组读取完成": "Administrators group read completed",
    "用户已创建": "User created",
    "已加入 SSO Administrators": "was added to SSO Administrators",
    "创建用户失败": "User creation failed",
    "加入管理员组失败": "Failed to add to Administrators",
    "已删除": "Deleted",
    "删除失败": "Delete failed",
    "密码已重置": "Password reset",
    "重置失败": "Reset failed",
    "查询完成": "Query completed",
    "已请求取消": "Cancellation requested",
    "清理项已登记": "cleanup item registered",
    "尚无已收集凭据": "No credentials have been collected.",
    "已复制 %d 条凭据": "Copied %d credentials",
    "输出已取回": "output retrieved",
    "一键打通开始": "Guided assessment started",
    "一键打通完成": "Guided assessment completed",
    "一键打通未成功": "Guided assessment did not complete successfully",
    "测试报告已导出": "Assessment report exported",
    "登录失败": "Sign-in failed",
    "清单刷新完成": "Inventory refresh completed",
    "清单已刷新": "Inventory refreshed",
    "先在清单中选择一台 VM": "Select a VM from the inventory first.",
    "确认失败": "Confirmation failed",
    "这是对客户资产的写操作，请确认 RoE 允许。": "This changes a customer asset. Confirm that the rules of engagement permit it.",
    "电源操作失败": "Power operation failed",
    "导出失败": "Export failed",
    "本机未安装 VMware OVF Tool。": "VMware OVF Tool is not installed locally.",
    "从账号库删除": "Delete from the saved account list",
    "请先选择一条记录": "Select a record first.",
    "账号库为空": "The saved account list is empty.",
    "已带入账号库账户": "Loaded saved account",
    "清理方案已生成": "Cleanup plan generated",
    "已复制清理命令": "Cleanup commands copied",
    "目标残留已清除": "Assessment artifacts removed from target",
})

_CJK = re.compile(r"[\u3400-\u9fff]")
_ORDERED = sorted(_REPLACEMENTS.items(), key=lambda item: len(item[0]), reverse=True)


def tr(value):
    """Translate a user-facing value while preserving non-text data."""
    if not isinstance(value, str) or not _CJK.search(value):
        return value
    result = value
    for source, target in _ORDERED:
        result = result.replace(source, target)
    return result


_INSTALLED = False


def install_english_ui(tk, ttk, filedialog, messagebox):
    """Patch Tk presentation calls so existing GUI behavior remains untouched."""
    global _INSTALLED
    if _INSTALLED or tk is None:
        return
    _INSTALLED = True

    def patch_constructor(cls):
        original = cls.__init__
        def translated(self, *args, **kwargs):
            if "text" in kwargs:
                kwargs["text"] = tr(kwargs["text"])
            if "values" in kwargs and isinstance(kwargs["values"], (tuple, list)):
                kwargs["values"] = type(kwargs["values"])(tr(v) for v in kwargs["values"])
            return original(self, *args, **kwargs)
        cls.__init__ = translated

    for cls in (
        tk.Label, tk.Button, tk.Checkbutton, tk.Radiobutton, tk.LabelFrame,
        tk.Menubutton, ttk.Label, ttk.Button, ttk.Checkbutton, ttk.Radiobutton,
        ttk.LabelFrame, ttk.Menubutton,
    ):
        patch_constructor(cls)

    original_add = ttk.Notebook.add
    def notebook_add(self, child, **kw):
        if "text" in kw:
            kw["text"] = tr(kw["text"])
        return original_add(self, child, **kw)
    ttk.Notebook.add = notebook_add

    original_heading = ttk.Treeview.heading
    def tree_heading(self, column, option=None, **kw):
        if "text" in kw:
            kw["text"] = tr(kw["text"])
        return original_heading(self, column, option, **kw)
    ttk.Treeview.heading = tree_heading

    original_menu_add = tk.Menu.add_command
    def menu_add(self, cnf=None, **kw):
        if isinstance(cnf, dict) and "label" in cnf:
            cnf = dict(cnf)
            cnf["label"] = tr(cnf["label"])
        if "label" in kw:
            kw["label"] = tr(kw["label"])
        return original_menu_add(self, cnf, **kw)
    tk.Menu.add_command = menu_add

    original_insert = tk.Text.insert
    def text_insert(self, index, chars, *args):
        return original_insert(self, index, tr(chars), *args)
    tk.Text.insert = text_insert

    original_title = tk.Wm.wm_title
    def window_title(self, string=None):
        return original_title(self, tr(string) if string is not None else None)
    tk.Wm.wm_title = window_title
    tk.Wm.title = window_title

    original_set = tk.StringVar.set
    def stringvar_set(self, value):
        return original_set(self, tr(value))
    tk.StringVar.set = stringvar_set

    for name in ("showinfo", "showwarning", "showerror", "askyesno", "askokcancel"):
        original = getattr(messagebox, name)
        def wrapper(title=None, message=None, _original=original, **options):
            return _original(tr(title), tr(message), **options)
        setattr(messagebox, name, wrapper)

    for name in ("askopenfilename", "asksaveasfilename"):
        original = getattr(filedialog, name)
        def file_wrapper(_original=original, **options):
            if "title" in options:
                options["title"] = tr(options["title"])
            if "filetypes" in options:
                options["filetypes"] = [
                    (tr(label), pattern) for label, pattern in options["filetypes"]
                ]
            return _original(**options)
        setattr(filedialog, name, file_wrapper)
