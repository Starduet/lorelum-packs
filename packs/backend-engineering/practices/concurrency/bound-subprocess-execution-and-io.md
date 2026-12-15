---
id: backend-engineering.concurrency.bound-subprocess-execution-and-io
title: Invoke Subprocesses Safely with Bounded Stdio, Timeouts, and Cleanup
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: spawning external CLI commands or child processes from a backend service, daemon, or CLI tool, passing external arguments, capturing stdout/stderr pipes, or enforcing child timeouts
anti_patterns:
  - id: backend-engineering.concurrency.shell-injection-pipe-deadlock-or-orphan-child
    name: Interpolate arguments into a shell, deadlock unread pipes, or leak timed-out children
    description: Passing untrusted values through a shell enables command injection, stopping reads or waiting with unread pipes deadlocks the child, and unhandled timeouts leave orphan processes holding locks or ports.
    severity: warn
---

**Reminder:** Spawn child processes via argv arrays (never shell interpolation), drain piped `stdout`/`stderr` concurrently, and explicitly kill + reap timed-out child trees.
- **No shell interpolation & Windows `.bat`/`.cmd` caveat:** Use `execFile`/`spawn` (`shell: false`), `subprocess.run([...], shell=False)`, `exec.Command`, or `Command::new`. Never pass untrusted args to Windows `.bat`/`.cmd` even with `shell: false` (routes via `cmd.exe`, or Node 24 throws `EINVAL`)—call the `.exe` or allowlist strictly. Use `--` / Git `--end-of-options` where supported, and reject leading `-` otherwise.
- **Pipe deadlock & timeout reaping:** Calling `proc.wait()` with unread pipes deadlocks once the OS pipe buffer fills—drain `stdout`/`stderr` concurrently (past a byte cap, either **keep draining & discarding** or **terminate the child**; send unneeded streams to `DEVNULL`). Python `Popen.communicate(timeout=...)` leaves the child running on `TimeoutExpired`—always kill + reap, and note that inherited pipe FDs held by grandchildren can still hang a second `communicate()` unless you terminate the entire process tree (POSIX process groups `setpgid`/kill `-pgid` or Windows Job Objects) or bound the final wait.

**Limits:** Fixed internal commands with no external args and single-binary commands spawning no grandchildren need no process-group or Job Object machinery.
