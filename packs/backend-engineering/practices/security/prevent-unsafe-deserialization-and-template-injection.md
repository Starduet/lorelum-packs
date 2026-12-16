---
id: backend-engineering.security.prevent-unsafe-deserialization-and-template-injection
title: Avoid Unsafe Deserializers, Prototype Pollution, and Server-Side Template Injection
stage: implementation
severity: warn
tech_stack: [backend]
applies_when: deserializing untrusted YAML, binary, or JSON payloads, deep-merging user objects into server objects, or rendering user-editable email, PDF, webhook, or notification templates on the server
anti_patterns:
  - id: backend-engineering.security.unsafe-deserialize-proto-or-ssti
    name: Use code-executing deserializers, pollute object prototypes on merge, or eval user templates
    description: Calling yaml.load/pickle on untrusted input, deep-merging __proto__/constructor keys, or rendering caller-supplied strings in full template engines enables remote code execution or privilege escalation.
    severity: warn
---

**Reminder:** Never feed untrusted data into code-executing deserializers, unguarded deep merges, or full server-side template engines.
- **Safe deserializers & prototype-pollution guards:** Always use data-only parsers (`yaml.safe_load`, `JSON.parse`, protobuf/msgpack schemas)—never Python `pickle`/`yaml.load` (unsafe loader), Java/PHP object deserialization, or JS `eval`/`new Function` on untrusted bytes. In JavaScript/TypeScript deep-merge, dot-path setters, or dynamic property writes (`obj[k] = v`), explicitly reject `__proto__`, `constructor`, and `prototype` keys (or use `Object.create(null)` / `Map`).
- **Prevent Server-Side Template Injection (SSTI):** Never pass user-editable strings (custom email templates, PDF invoices, webhook/workflow expressions) as the **template source** into Jinja2, Handlebars, EJS, Pug, Go `text/template` with sensitive funcs, or `eval`—use logic-less/sandboxed interpolation (strict variable allowlists, auto-escaping) with zero access to process env, filesystem, or object internals.

**Limits:** Trusted developer-checked static template files compiled into the repo (where user input is passed strictly as template *data*, never as template source) are safe when auto-escaping matches the output format.
