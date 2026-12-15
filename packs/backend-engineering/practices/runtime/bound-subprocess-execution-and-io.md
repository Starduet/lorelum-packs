---
id: backend-engineering.runtime.bound-subprocess-execution-and-io
title: Invoke Subprocesses Safely with Bounded Stdio, Timeouts, and Cleanup
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: spawning external CLI commands or child processes from a backend service, daemon, or CLI tool, passing external arguments, capturing stdout/stderr pipes, or enforcing child timeouts
anti_patterns:
  - id: backend-engineering.runtime.shell-injection-pipe-deadlock-or-orphan-child
    name: Interpolate arguments into a shell, deadlock unread pipes, or leak timed-out children
    description: Passing untrusted values through a shell enables command injection, stopping reads or waiting with unread pipes deadlocks the child, and unhandled timeouts leave orphan processes holding locks or ports.
    severity: warn
---

**Decision:** Spawn commands via executable + argv arrays (never interpolating untrusted strings into a shell), drain piped `stdout`/`stderr` concurrently with a clear cap-overflow policy, and explicitly kill and reap timed-out or cancelled children.
- **No shell interpolation—and watch Windows `.bat`/`.cmd`:** Use direct argv arrays (`execFile`/`spawn` `shell: false`, Python `subprocess.run([...], shell=False)`, Go `exec.Command`, Rust `Command::new`). On Windows, never pass untrusted args to `.bat`/`.cmd` even with `shell: false` (Windows routes batch files via `cmd.exe`, or Node 24 throws `EINVAL`)—call the `.exe` or allowlist strictly. Use `--` / Git `--end-of-options` where supported, and reject leading `-` values otherwise.
- **Drain piped `stdout`/`stderr` concurrently without deadlock:** Calling `proc.wait()` with unread pipes deadlocks once the ~64 KB OS pipe buffer fills. Drain both concurrently; on a capture byte cap, either **keep draining and discarding** or **terminate the child** (stopping reads while calling `wait()` deadlocks). Send unneeded streams to `DEVNULL`/inherited stdio.
- **Kill, reap, and clean up child trees:** Timeout exceptions do not always kill children—Python `Popen.communicate(timeout=...)` raises `TimeoutExpired` while leaving the child running (must call `proc.kill()` + second `proc.communicate()` to reap). Close pipe FDs on errors; for tools spawning grandchildren (shells, build runners), use a POSIX process group (`setpgid`/kill `-pgid`) or Windows Job Object.

**Limits:** Fixed internal commands with no external arguments and single-binary tools that never spawn grandchildren do not need process-group or Job Object machinery.

**Example:** `Popen(f"git diff {path}", shell=True, stdout=PIPE)` + `wait(timeout=10)` allows shell injection, deadlocks past 64 KB, and orphans `git` on timeout. `["git", "diff", "--", path]` (`shell=False`), concurrent capped draining, and `kill()` + reap fix all three.
