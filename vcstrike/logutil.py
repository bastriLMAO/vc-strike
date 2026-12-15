"""Runtime logging to a file beside the executable or source launcher.

Purpose: retain operational evidence for troubleshooting and maintenance.
Each run creates `vc-strike-<tag>-<timestamp>.log`.

Recorded data:
  - environment header, version, platform, DPI, and packaging mode
  - GUI operations, results, and errors
  - CLI stdout/stderr output
  - full unhandled-exception tracebacks
  - normalized session output with ANSI sequences removed
"""
import os
import sys
import threading
import time

_lock = threading.Lock()
_state = {"fh": None, "path": None}


def log_dir():
    """Return the executable directory when packaged, otherwise the working directory."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.getcwd()


def path():
    return _state["path"]


def start(tag="run"):
    """Open this run's log file or return the existing path if already started."""
    with _lock:
        if _state["fh"]:
            return _state["path"]
        candidates = [log_dir(), os.getcwd(), os.path.join(
            os.environ.get("TEMP", os.path.expanduser("~")), "vc-strike")]
        last_err = None
        for d in candidates:
            try:
                os.makedirs(d, exist_ok=True)
                name = "vc-strike-%s-%s.log" % (tag, time.strftime("%Y%m%d-%H%M%S"))
                p = os.path.join(d, name)
                fh = open(p, "a", encoding="utf-8", errors="replace")
                _state["fh"] = fh
                _state["path"] = p
                break
            except OSError as e:
                last_err = e
        else:
            return None
        if _state["path"] != os.path.join(candidates[0], os.path.basename(_state["path"])):
            _write_locked("w", "Preferred log directory is not writable (%s); using %s (%s)"
                          % (candidates[0], _state["path"], last_err))
        _write_locked("i", "== VC-Strike session started ==")
        return _state["path"]


def _write_locked(level, msg):
    """Caller must hold _lock; used internally to avoid non-reentrant deadlocks."""
    fh = _state["fh"]
    if not fh:
        return
    try:
        fh.write("[%s] [%s] %s\n" % (time.strftime("%H:%M:%S"), level, msg))
        fh.flush()
    except Exception:
        pass


def write(level, msg):
    """Write a timestamped, level-tagged entry."""
    with _lock:
        _write_locked(level, msg)


def raw(chunk):
    """Write raw text without a timestamp for session streams, tracebacks, or tee output."""
    if not chunk:
        return
    with _lock:
        fh = _state["fh"]
        if not fh:
            return
        try:
            fh.write(chunk)
            if not chunk.endswith("\n"):
                fh.write("\n")
            fh.flush()
        except Exception:
            pass


def finish(note="Session ended"):
    with _lock:
        _write_locked("i", "== %s ==" % note)
        fh = _state["fh"]
        _state["fh"] = None
        try:
            if fh:
                fh.close()
        except Exception:
            pass


class StdoutTee:
    """Mirror print output into the CLI log file."""

    def __init__(self, orig):
        self._orig = orig

    def write(self, s):
        self._orig.write(s)
        raw(s)
        return len(s)

    def flush(self):
        try:
            self._orig.flush()
        except Exception:
            pass


def install_stdout_tee():
    if not isinstance(sys.stdout, StdoutTee):
        sys.stdout = StdoutTee(sys.stdout)
    if not isinstance(sys.stderr, StdoutTee):
        sys.stderr = StdoutTee(sys.stderr)


def install_excepthook():
    orig = sys.excepthook

    def hook(t, v, tb):
        import io
        import traceback
        write("!", "Unhandled exception: %r" % (v,))
        buf = io.StringIO()
        traceback.print_exception(t, v, tb, file=buf)
        raw(buf.getvalue())
        orig(t, v, tb)

    sys.excepthook = hook
