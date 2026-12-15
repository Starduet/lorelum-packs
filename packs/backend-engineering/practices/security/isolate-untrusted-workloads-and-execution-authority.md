---
id: backend-engineering.security.isolate-untrusted-workloads-and-execution-authority
title: Isolate Untrusted Code, Plugins, and Heavy Converters Outside Host Privileges
stage: design
severity: warn
tech_stack: [backend]
applies_when: executing user-supplied code, serverless functions, CI build jobs, third-party plugins, headless browser renders, or complex document/media/archive converters (FFmpeg, ImageMagick, LibreOffice, PDF/HTML renderers) on backend infrastructure
anti_patterns:
  - id: backend-engineering.security.run-untrusted-workload-with-host-authority
    name: Run untrusted code or complex parsers in-process or with application credentials and unrestricted resources
    description: Running user scripts, plugins, or native media/document converters with the API server's IAM role, network access, or unbounded CPU/RAM/disk lets parser exploits or hostile code steal secrets or take down the host.
    severity: warn
---

**Decision:** Treat user-supplied code, third-party plugins, and complex native parsers/renderers as **untrusted execution**—run them in a strong OS/sandbox isolation boundary with zero ambient host credentials, explicit CPU/memory/disk/time limits, restricted filesystem and egress networking, and guaranteed cleanup on failure.
- **Never rely on language sandboxes alone or share app credentials:** Node `vm` is **not** a security boundary, and running FFmpeg, LibreOffice, ImageMagick, headless Chromium, or user plugins inside the API process/container exposes app env vars, DB credentials, and cloud instance metadata (`169.254.169.254`) to any RCE or SSRF bug. Match isolation strength to the threat: hardened unprivileged containers (user namespaces, dropped Linux capabilities, `seccomp`, read-only rootfs—which still **share the host Linux kernel**) provide defense-in-depth for native parsers, whereas arbitrary untrusted multi-tenant code calls for kernel-isolation sandboxes (microVMs like Firecracker/Kata, user-space kernels like gVisor `runsc`, or isolated Wasm runtimes for pure compute)—always with **no ambient IAM roles, DB secrets, or internal VPC access**.
- **Enforce hard resource & egress bounds outside the workload:** Cap wall time, CPU quota, RAM, PIDs/fork bombs, and scratch disk space via OS/cgroup/hypervisor controls (not merely self-reported in-script limits), and enforce default-deny egress (routing any permitted outbound fetches through an explicit egress proxy). Pass only the minimum scoped inputs and collect bounded outputs.
- **Guarantee teardown & clean scratch state:** Use ephemeral workspaces/containers destroyed after each run (even on timeout, OOM-kill, or crash) so one tenant's artifacts, temp files, or compromised processes can never persist into the next tenant's execution.

**Limits:** Purely trusted first-party code operating on strictly validated structured data (JSON/SQL) without invoking native untrusted-format converters or user scripts does not need microVM sandboxing; local single-user developer CLIs executing the user's own repo code operate under the user's local trust model unless explicitly running untrusted third-party inputs.

**Example:** An API server invokes headless Chromium and ImageMagick directly inside the main web container that holds `DATABASE_URL`, `STRIPE_SECRET_KEY`, and VPC access; a crafted HTML/SVG input reads internal metadata and exhausts container RAM, crashing live API requests. Offloading conversion to an ephemeral, unprivileged, network-restricted sandbox worker with cgroup CPU/RAM/disk/PID caps and zero secrets contains both exploit and blast radius.
