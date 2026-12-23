---
doc_type: docs-hub-menu-overview
menu_slug: accounting-asset-category
menu_name: Asset Category
lang: en
version: 1.2
last_updated: 2026-12-23
status: review
audience: help-center
source_type: derived
source_ref: null
notes: Derived from qa-docs accounting-asset-category 1.4.
---

### Asset Category

**Asset Category** stores the default depreciation setup: method, month gap, number of postings, salvage percent, and posting day. When an asset schedule is saved on the asset detail, these numbers are copied.

### How to use it

1. Create a category and fill in the depreciation settings. The info icons next to each label and the simulation below the form explain every field.
2. Save, then assign the category to the asset product.
3. Build the schedule from the asset detail with **Generate Depreciation Plan**, then **Save Plan**.

### Keep in mind

- Changing the category does not change a schedule that is already saved.
- Written Down Value needs a salvage above 0%. A category with 0% salvage cannot be saved.
- Written Down Value and Double Declining only accept a month gap of 1, 2, 3, 4, 6, or 12. Any other gap cannot be saved.
- Manual fills the dates only. Amounts are entered on the asset.
- Posting day must be between `1` and `30`. Day `31` is rejected with an on-screen message so every month including February stays valid.
- Total Number of Depreciation represents the number of schedule postings/months (e.g. `36` with gap `1` = 36 months).
- An inactive category no longer appears in the category dropdown on products.
- The category posting day is only the default. On the asset detail you can use another posting day for that one asset.
