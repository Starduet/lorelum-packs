---
id: backend-engineering.storage.design-object-storage-and-large-file-flows
title: Bind Verified Object Identity and Lifecycle Safety in Large-File Storage Flows
stage: design
severity: warn
tech_stack: [backend]
applies_when: implementing user file uploads, media/attachment storage, large binary downloads, S3/GCS/R2 presigned URLs, multipart uploads, or uploaded file verification and cleanup
anti_patterns:
  - id: backend-engineering.storage.unverified-overwrite-or-proxy-bloat
    name: Expose mutable object keys after verification, proxy huge uploads in RAM, or leak incomplete multiparts
    description: Publishing an object by mutable key while a presigned upload URL remains reusable lets attackers swap file B after file A passes scanning, while buffering huge uploads in RAM or ignoring multipart cleanup exhausts resources.
    severity: warn
---

**Decision:** Guarantee that **the exact immutable bytes or object version that passed verification is what readers receive** (closing post-scan overwrite races), offload large binary transfers via provider-verified direct-upload flows where appropriate, verify real content bytes rather than client headers, and reclaim orphan objects and incomplete multipart uploads.
- **Close the post-verification object-swap window (immutable publication):** Presigned upload URLs are typically **not** single-use during their validity window: a client can upload benign File A, let your scanner mark the key `ready`, and immediately reuse the same presigned URL to overwrite that key with malicious File B. Enforce an immutable identity invariant via one of: (1) bucket versioning—record and serve only the exact verified `versionId`/`generation`; (2) conditional create cryptographically bound in signed headers (e.g., S3 presigned `PUT` with `if-none-match` in `X-Amz-SignedHeaders`, or GCS signed `PUT` with `x-goog-if-generation-match: 0`—note S3 presigned `POST` does not support `If-None-Match: *`, and do not delete/re-open the key before the upload grant expires); or (3) upload into a private quarantine prefix, scan, and publish **the exact verified `versionId` or the exact scanned bytes** into an uploader-inaccessible published prefix (an unversioned `CopyObject` by key alone still copies a late overwrite).
- **Match direct upload constraints to the actual provider & SDK:** Offloading large uploads/downloads off API pods avoids extra data-plane hops, memory exhaustion, and gateway timeouts—check the exact provider/SDK mechanism for size caps (e.g., S3 presigned `PUT` binds an exact `Content-Length` if signed, whereas enforcing a max range uses S3 presigned `POST` policies `content-length-range` or GCS `x-goog-content-length-range`; on multipart uploads, validate final size, part count, and completion ownership). Serve untrusted downloads via short-lived presigned URLs with `Content-Disposition: attachment` on an isolated origin (never inline HTML/SVG on your app's cookie origin).
- **Verify real content & clean up abandoned uploads:** Inspect magic bytes/headers (or transcode/scan in an isolated worker) rather than trusting client extensions or `Content-Type`. Confirm that abandoned `pending` uploads and incomplete multipart parts have an active cleanup mechanism (provider lifecycle rules such as S3 `AbortIncompleteMultipartUpload`, provider defaults where guaranteed, or a sweeper), and delete storage objects asynchronously after DB commit.

**Limits:** Streaming through an API server can be completely legitimate for compliance inspection, on-the-fly encryption, internal-only storage, single-host CLIs, or small bounded payloads when streamed with pre-allocation byte caps and timeouts.

**Example:** A client uploads a clean PNG via a 15-minute presigned PUT URL, waits for the scanner to mark `files/123` active, then overwrites `files/123` with an HTML/SVG exploit using the same still-valid URL. Uploading to a quarantine prefix (or pinning the scanned `versionId` / conditional create) and copying verified bytes to an uploader-inaccessible published bucket closes the swap window.
