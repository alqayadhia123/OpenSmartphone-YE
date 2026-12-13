# Source and evidence register

**Purpose:** list primary references used to guide engineering decisions and identify what each source can and cannot prove. A source link is not evidence that the project has implemented or passed a feature.

## 1. Source quality rules

Priority order:
1. Manufacturer datasheets, hardware design guides, firmware release notes and official product documentation.
2. Standards bodies and regulator/operator publications.
3. Official upstream project documentation and source repositories.
4. Peer-reviewed research and recognized technical publications.
5. Community posts and forums as leads only; never sole evidence for safety, compatibility or compliance.

For each relied-upon source, capture exact URL, title, publisher, revision/publication date, access date, relevant section/page, local snapshot/hash when legally permitted, and the claim it supports. Record conflicts rather than selecting the convenient source.

## 2. Core reference register

| ID | Primary source | Engineering relevance | Limitations / required follow-up |
|---|---|---|---|
| SRC-001 | [Raspberry Pi Compute Module 5 documentation](https://www.raspberrypi.com/documentation/computers/compute-module.html) | CM5 product documentation, interfaces and module variants | Does not prove suitability as a finished phone; check exact module and carrier revisions |
| SRC-002 | [Raspberry Pi CM5 product page](https://www.raspberrypi.com/products/compute-module-5/) | Official product configuration and availability | Verify current SKU, lifecycle, thermal and power data at selection time |
| SRC-003 | [ModemManager documentation](https://www.freedesktop.org/software/ModemManager/) | Linux modem management architecture and supported interfaces | Exact modem support depends on chipset, firmware, plugin and OS version |
| SRC-004 | [ModemManager project repository](https://gitlab.freedesktop.org/mobile-broadband/ModemManager) | Source, issue history and release evidence | Pin reviewed release/commit; repository activity alone is not product certification |
| SRC-005 | [NetworkManager documentation](https://networkmanager.dev/docs/) | Linux network configuration and connectivity | Does not prove a particular modem or carrier profile works |
| SRC-006 | [3GPP specifications portal](https://www.3gpp.org/specifications) | Cellular standards and protocol references | Standards conformance does not guarantee operator provisioning or interoperability |
| SRC-007 | [GSMA](https://www.gsma.com/) | Mobile industry and device/operator guidance | Use specific current documents; general pages are not a carrier compatibility matrix |
| SRC-008 | [Bluetooth SIG specifications](https://www.bluetooth.com/specifications/) | Bluetooth stack and qualification references if Bluetooth is included | Optional subsystem; qualification depends on final implementation |
| SRC-009 | [Linux kernel documentation](https://docs.kernel.org/) | Kernel interfaces, drivers, power management and security | Verify exact kernel version and device-tree/driver support |
| SRC-010 | [Phosh documentation](https://phosh.mobi/) | Linux mobile shell evaluation | Device integration, packaging and telephony experience must be tested on target hardware |
| SRC-011 | [Debian documentation](https://www.debian.org/doc/) | OS packaging, updates and system administration | Distribution choice remains open; check current release support |
| SRC-012 | [GitHub Actions documentation](https://docs.github.com/actions) | CI workflow behavior and security practices | Does not prove project CI passed; use run logs and commit SHA |
| SRC-013 | [SPDX License List](https://spdx.org/licenses/) | Canonical license identifiers | A license identifier does not establish that a source file is correctly licensed |
| SRC-014 | [REUSE Specification](https://reuse.software/spec/) | File-level copyright/license metadata | Adopt only after checking repository-wide compatibility and tooling |

## 3. Regional primary sources

No current Yemen operator band/service claim is marked verified in this register. Add current official operator and regulator sources only after locating the exact applicable publication or receiving written confirmation. Do not fill this gap with crowdsourced coverage maps or modem reseller claims.

## 4. Project evidence records

Add a record for every source used to justify a component, requirement or public compatibility claim:

```yaml
source_id: SRC-###
title:
publisher:
url:
document_revision:
publication_date:
accessed_utc:
section_or_page:
claim_supported:
claim_scope:
limitations:
local_snapshot:
sha256:
reviewed_by:
status: candidate
```

## 5. Review cadence

Review vendor datasheets, firmware notes, operator evidence and upstream support before each hardware selection, major release and public compatibility statement. Mark links that have moved or become unavailable; do not silently replace a source with an unrelated page.
