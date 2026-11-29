import { test, expect } from '@playwright/test';

test('mvp quick navigation smoke', async ({ page }) => {
  await page.goto('http://localhost:3000');
  await expect(page.getByText('Personal AI Quant Trading MVP')).toBeVisible();
  await page.goto('http://localhost:3000/markets');
  await expect(page.getByText('Explore normalized market data')).toBeVisible();
  await page.goto('http://localhost:3000/strategies/new');
  await expect(page.getByText('Create a no-code strategy')).toBeVisible();
  await page.goto('http://localhost:3000/ai-builder');
  await expect(page.getByText('Generate and refine simulation-only strategies')).toBeVisible();
  await page.goto('http://localhost:3000/paper-trading');
  await expect(page.getByText('Supervise simulation-only paper bots')).toBeVisible();
  await page.goto('http://localhost:3000/portfolio');
  await expect(page.getByText('Review simulated portfolio allocations and PnL')).toBeVisible();
});
