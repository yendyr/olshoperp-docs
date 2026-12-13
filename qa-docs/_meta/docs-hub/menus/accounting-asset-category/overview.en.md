---
doc_type: docs-hub-menu-overview
menu_slug: accounting-asset-category
menu_name: Asset Category
lang: en
version: 1.0
last_updated: 2026-12-13
status: review
audience: help-center
source_type: derived
source_ref: null
notes: Derived from qa-docs accounting-asset-category 1.2.
---

### Asset Category

**Asset Category** stores the default depreciation setup: method, month gap, number of postings, salvage percent, and posting day. **Generate** on an asset copies these numbers.

### How to use it

1. Create a category and fill in the depreciation settings.
2. Save, then assign the category to the asset product.
3. Generate the schedule from the asset detail.

### Keep in mind

- Changing the category does not change a schedule that already exists.
- Written Down Value needs a salvage above 0%.
- Written Down Value and Double Declining only accept a month gap of 1, 2, 3, 4, 6, or 12.
- Manual fills the dates only. Amounts are entered on the asset.
