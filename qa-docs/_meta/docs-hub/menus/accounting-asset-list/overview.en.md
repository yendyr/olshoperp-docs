---
doc_type: docs-hub-menu-overview
menu_slug: accounting-asset-list
menu_name: Asset List
lang: en
version: 1.1
last_updated: 2026-12-13
status: review
audience: help-center
source_type: derived
source_ref: null
notes: Derived from qa-docs accounting-asset-list 1.3.
---

### Asset List

**Asset List** shows fixed assets in the warehouse you select. Open one asset to create its depreciation schedule and to see journals that have already posted.

### How to use it

1. Choose a warehouse and apply.
2. Open the asset detail.
3. On the list, **Unit Price** stays the purchase price. **Accumulated Depreciation** and **Price After Depreciation** follow approved depreciation journals.
4. In **Depreciation Schedule**, click **Generate** when no schedule exists yet. The plan card uses the category copy from that moment.
5. Make the amount total match the depreciable value, then **Save**.
6. After one Approved depreciation journal exists, the date and amount become text. Later rows still post on their own.

### Example

Price 48,000, 5% salvage, 60 monthly rows, starting 1 February 2026. Each row is 760. The final accumulated amount is 45,600.

### Keep in mind

- Generate runs once.
- A draft journal does not lock the schedule.
- Editing the asset category after Generate does not change the schedule or the plan card.
- The stock purchase price does not fall when a journal posts.
