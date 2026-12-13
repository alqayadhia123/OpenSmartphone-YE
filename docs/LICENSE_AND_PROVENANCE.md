# License, copyright and provenance policy

**Status:** project-wide license is currently undecided according to the root README. This policy does not retroactively license existing files.

## 1. No implied license

A public GitHub repository is not automatically open-source licensed. Until the repository contains an approved root license and file-level notices where needed:
- Do not claim that the whole project is OSI-approved open source.
- Do not copy, redistribute, modify or bundle third-party code based only on public availability.
- Treat files with unclear authorship or licensing as **license unknown**.
- Do not assume that an asset, CAD model, font, firmware blob or dataset shares the code license.

The project owner must select and approve a license before publishing a release that invites reuse.

## 2. File-level provenance

Every imported or generated artifact must have a traceable origin. Record:
- File path and purpose.
- Author/organization and original source URL.
- Original license and required notices.
- Retrieval date and source revision/hash.
- Local modifications and patch/commit references.
- Whether redistribution and commercial use are permitted.
- Any attribution, share-alike, patent, trademark or notice obligations.

For generated content, record the tool/model and prompt or generation process when material to reproducibility; generated content still requires copyright and third-party similarity review.

## 3. Dependency and asset controls

- Prefer dependencies with OSI-approved licenses compatible with the intended distribution.
- Record direct and transitive dependencies, versions and licenses.
- Keep firmware, binary blobs, fonts, icons, CAD, photos, datasets and documentation under separate provenance review.
- Do not commit secrets, personal data, SIM identifiers, private keys or operator credentials.
- Preserve upstream copyright and license notices when modification and redistribution are permitted.
- Use SPDX identifiers only when the corresponding license is actually applicable.

## 4. Recommended repository metadata

After project-owner approval, add:
- Root `LICENSE` with the chosen license text.
- `NOTICE` for attribution obligations where required.
- `THIRD_PARTY_NOTICES.md` for bundled components.
- SPDX headers or REUSE-compatible metadata where appropriate.
- Dependency lockfiles and an SBOM for release candidates.

Do not add a license file with a guessed license or use a license badge before approval.

## 5. Provenance record template

```yaml
artifact_path:
artifact_type: source | binary | cad | image | font | dataset | documentation
origin:
author_or_publisher:
source_url:
source_revision:
retrieved_utc:
sha256:
license_spdx:
license_evidence:
modifications:
redistribution_allowed: unknown
commercial_use_allowed: unknown
required_notices: []
review_status: pending
reviewer:
```

## 6. Release gate

A release candidate is blocked while any shipped artifact has unresolved ownership or incompatible license terms. The project owner approves the project license, third-party notices and release provenance before tagging or distribution.
