---
doc_type: docs-hub-menu-overview
menu_slug: accounting-asset-list
menu_name: Asset List
lang: en
version: 1.3
last_updated: 2026-12-23
status: review
audience: help-center
source_type: derived
source_ref: null
notes: Derived from qa-docs accounting-asset-list 1.5.
---

### Asset List

**Asset List** shows fixed assets in the warehouse you select. Open one asset to build its depreciation schedule and to see journals that have already posted.

### How to use it

1. Choose a warehouse and apply.
2. Open the asset detail.
3. On the list, **Unit Price** stays the purchase price. **Accumulated Depreciation** and **Price After Depreciation** follow approved depreciation journals.
4. In **Depreciation Schedule**, click **Generate Depreciation Plan** when no schedule exists yet. Pick the **Start Month & Year** and, if needed, a **Posting Day**. The system shows a preview that is not saved yet.
5. Make the amount total match the depreciable value, make sure no row is **Cannot Post**, then click **Save Plan**.
6. Picked the wrong start month or posting day and no journal has posted yet? Click **Reset Plan**, then generate again.
7. After one Approved depreciation journal exists, the schedule is locked. Date and amount become text and **Reset Plan** disappears. Later rows still post on their own.

### Example

Price 48,000, 5% salvage, 60 monthly rows, starting 1 February 2026. Each row is 760. The final accumulated amount is 45,600.

### Keep in mind

- **Fix Asset** products require **Serial Number** tracking so every unit enters as a single asset and stays intact when transferred.
- The preview is not saved. The schedule exists only after **Save Plan**.
- While the schedule is not locked, the screen warns that once the first journal posts, the plan can no longer be edited or reset.
- A draft journal does not lock the schedule, but it blocks **Reset Plan**.
- A row whose date is more than 6 months old, falls in a closed accounting period, or has missing depreciation accounts in Product COA Group is marked **Cannot Post** and blocks **Save Plan**. Future dates can be saved.
- Editing the asset category after the schedule is saved does not change the schedule or the plan card.
- The stock purchase price does not fall when a journal posts.
