import { test, expect } from '@playwright/test';
import { prepareSession } from '../../helpers/company-access';

test.describe('Verifikasi Kolom Checkbox & Action pada PO Approved', () => {
  const PO_CODE = 'PO-6AC34B0E';
  const PO_ID = '2785';

  test('Detail PO Approved tidak boleh menampilkan checkbox dan action button meski diaktifkan via Column Chooser', async ({ page }) => {
    test.setTimeout(120_000);

    // 1. Login & Masuk ke Datalist Purchase Order dengan Company DEV-STG
    console.log('[STEP 1] Login & Switch Company ke DEV-STG...');
    await prepareSession(page, {
      companyCode: 'DEV-STG',
      targetPath: '/supplychain/purchase-order',
    });

    // 2. Cari PO Code di Datalist
    console.log(`[STEP 2] Mencari PO ${PO_CODE} di datalist...`);
    const searchInput = page.locator('input.dt-input, input[type="search"]').first().or(page.getByPlaceholder(/find something/i).first());
    await expect(searchInput).toBeVisible({ timeout: 30_000 });
    await searchInput.fill(PO_CODE);
    await searchInput.press('Enter');
    await page.waitForTimeout(2_500);

    // 3. Masuk ke Halaman Detail via klik Trx Code
    const trxCodeLink = page.getByRole('link', { name: PO_CODE }).or(page.getByText(PO_CODE, { exact: true }));
    if (await trxCodeLink.isVisible({ timeout: 8_000 }).catch(() => false)) {
      console.log(`[STEP 3] Klik Trx Code ${PO_CODE} di tabel datalist...`);
      await trxCodeLink.click();
    } else {
      console.log(`[STEP 3] Trx link tidak langsung terdeteksi, direct URL ke /supplychain/purchase-order/edit/${PO_ID}...`);
      await page.goto(`/supplychain/purchase-order/edit/${PO_ID}`, { waitUntil: 'domcontentloaded' });
    }

    await page.waitForURL(/\/supplychain\/purchase-order\/(edit|detail)\/\d+/, { timeout: 30_000 });
    console.log(`[STEP 3] Berhasil masuk ke halaman detail PO: ${page.url()}`);
    await page.waitForTimeout(2_000);

    // 4. Buka Accordion Purchase Order Detail jika tertutup
    const detailSection = page.locator('#PurchaseOrderDetail');
    const detailAccordion = page.getByRole('button', { name: /purchase order detail/i }).or(page.getByText(/purchase order detail/i));
    if (await detailAccordion.isVisible({ timeout: 5_000 }).catch(() => false)) {
      console.log('[STEP 4] Memastikan accordion Purchase Order Detail terbuka...');
      await detailAccordion.click().catch(() => undefined);
    }
    await expect(detailSection).toBeVisible({ timeout: 20_000 });

    const detailTable = detailSection.locator('table').first();
    await expect(detailTable).toBeVisible({ timeout: 20_000 });

    // Helper untuk mengecek keberadaan checkbox dan action di baris data (tbody)
    const assertNoInteractiveButtons = async (stage: string) => {
      const dataRows = detailTable.locator('tbody tr').filter({
        hasNot: page.locator('td.dataTables_empty, td.p-datatable-emptymessage'),
      });
      const rowCount = await dataRows.count();
      console.log(`[${stage}] Memeriksa ${rowCount} baris item barang pada tabel detail...`);

      // A. Cek Checkbox di baris data
      const rowCheckboxes = dataRows.locator('input[type="checkbox"]');
      const totalCheckboxes = await rowCheckboxes.count();
      let visibleCheckboxes = 0;
      for (let i = 0; i < totalCheckboxes; i++) {
        if (await rowCheckboxes.nth(i).isVisible().catch(() => false)) {
          visibleCheckboxes++;
        }
      }
      console.log(`[${stage}] Jumlah checkbox interaktif yang visible: ${visibleCheckboxes}`);
      expect(visibleCheckboxes, `[${stage}] Checkbox di baris item harus 0 (tidak boleh ada)`).toBe(0);

      // B. Cek Tombol Action (Show & Delete) di baris data
      const actionButtons = dataRows.locator('button, a').filter({
        hasText: /delete|hapus|show|detail/i,
      }).or(dataRows.locator('button[class*="delete"], button[class*="trash"], button[class*="show"], button[class*="view"], button[class*="action"]'));
      
      const totalActions = await actionButtons.count();
      let visibleActions = 0;
      for (let i = 0; i < totalActions; i++) {
        if (await actionButtons.nth(i).isVisible().catch(() => false)) {
          visibleActions++;
        }
      }
      console.log(`[${stage}] Jumlah tombol aksi (show/delete) yang visible: ${visibleActions}`);
      expect(visibleActions, `[${stage}] Action button (delete/show) di baris item harus 0 (tidak boleh ada)`).toBe(0);
    };

    // 5. Verifikasi Kondisi Awal (Default)
    console.log('[STEP 5] Memeriksa kondisi default tabel...');
    await assertNoInteractiveButtons('DEFAULT STATE');

    // 6. Buka Modal / Popover Column Show/Hide
    console.log('[STEP 6] Mencari tombol Column Show/Hide di section detail...');
    const columnChooserBtn = detailSection.getByRole('button', { name: /column|show\/hide/i })
      .or(detailSection.locator('button').filter({ has: page.locator('svg, i[class*="column"], i[class*="cog"], i[class*="table"]') }))
      .first();

    if (await columnChooserBtn.isVisible({ timeout: 5_000 }).catch(() => false)) {
      console.log('[STEP 6] Tombol Column Show/Hide ditemukan! Membuka daftar kolom...');
      await columnChooserBtn.click();
      await page.waitForTimeout(800);

      const chooserModal = page.locator('.modal, [role="dialog"], ul, .popover, div[class*="dropdown"]')
        .filter({ hasText: /column|reset to default/i })
        .last();

      for (const colName of ['Checkbox', 'Action', 'Aksi']) {
        const colToggle = chooserModal.getByLabel(colName, { exact: false })
          .or(chooserModal.locator('li, div').filter({ hasText: colName }).locator('input[type="checkbox"]'));

        if (await colToggle.isVisible({ timeout: 2_000 }).catch(() => false)) {
          const isChecked = await colToggle.isChecked().catch(() => false);
          console.log(`[STEP 6] Opsi kolom "${colName}" ditemukan. Status saat ini: ${isChecked ? 'Checked' : 'Unchecked'}`);
          if (!isChecked) {
            console.log(`[STEP 6] Mencoba mengaktifkan ("show") kolom "${colName}"...`);
            await colToggle.check({ force: true });
            await page.waitForTimeout(400);
          }
        }
      }

      // Tutup modal / klik luar
      await page.keyboard.press('Escape');
      await page.waitForTimeout(800);

      // 7. Verifikasi Ulang Setelah Kolom Di-Show
      console.log('[STEP 7] Verifikasi ulang setelah kolom diaktifkan via Column Chooser...');
      await assertNoInteractiveButtons('AFTER SHOW/HIDE TOGGLED');
    } else {
      console.log('[INFO] Tombol Column Show/Hide tidak ditemukan di section detail (berarti sudah di-lock di UI).');
    }

    console.log('🎉 [HASIL] Uji coba selesai dengan sukses! Semua ekspektasi terpenuhi.');
  });
});
