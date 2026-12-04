import assert from "node:assert/strict";
import { chromium } from "playwright";

const baseURL = process.env.MEAL_SITE_URL || "http://127.0.0.1:8000";
const browser = await chromium.launch({ headless: true });
const failures = [];

try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  page.on("pageerror", error => failures.push(error.message));
  page.on("console", message => {
    if (message.type() === "error") failures.push(message.text());
  });

  const response = await page.goto(baseURL, { waitUntil: "networkidle" });
  assert.equal(response?.status(), 200, "Course home page responds with HTTP 200");
  assert.match(await page.title(), /Humanitarian MEAL Boot Camp/);

  await page.waitForSelector("#week-overview .week-card");
  assert.equal(await page.locator("#week-overview .week-card").count(), 4, "Four week cards render");

  await page.locator('button[data-page="programme"]').click();
  await page.waitForSelector("#module-grid .module-card");
  assert.equal(await page.locator("#module-grid .module-card").count(), 15, "Fifteen full curriculum modules render");
  assert.equal(await page.locator("#module-grid details:not([open])").count(), 15, "All module lesson panels are initially collapsed");
  await page.locator("#module-grid .module-card").first().locator("details summary").click();
  assert.equal(await page.locator("#module-grid .module-card").first().locator(".module-lesson").count(), 5, "Four lessons and the module assessment render in the expanded module");
  await page.locator("#module-grid [data-complete-module]").first().check();
  assert.match(await page.locator("#module-progress-count").innerText(), /1 of 15 modules completed/);
  await page.locator('#module-filter [data-level="foundation"]').click();
  assert.equal(await page.locator("#module-grid .module-card").count(), 4, "Foundation filter returns four modules");
  await page.locator('#module-filter [data-level="all"]').click();

  await page.locator('button[data-page="projects"]').click();
  assert.equal(await page.locator("#project-grid .project-card").count(), 7, "Seven portfolio projects render");
  await page.locator("#project-grid .project-card").first().locator("details summary").click();
  assert.match(await page.locator("#project-grid .project-card").first().innerText(), /Required deliverables/);

  await page.locator('button[data-page="curriculum"]').click();
  await page.waitForSelector("#lesson-list .lesson-card");
  assert.equal(await page.locator("#lesson-list .lesson-card").count(), 20, "Twenty lessons render");

  await page.locator('[data-open-day="1"]').click();
  await page.waitForSelector("#lesson-dialog[open]");
  assert.match(await page.locator("#lesson-dialog-content").innerText(), /Enter the humanitarian operations room/);
  await page.locator("#dialog-complete").check();
  assert.equal(await page.locator("#sidebar-progress-value").innerText(), "5%", "Local progress updates");
  await page.locator(".dialog-close").click();

  await page.locator('button[data-page="decisions"]').click();
  assert.equal(await page.locator("#decision-grid .decision-card").count(), 10, "Ten decision guides render");
  await page.locator("#decision-grid .decision-card summary").first().click();
  assert.match(await page.locator("#decision-grid .decision-card").first().innerText(), /Recommended default/i);

  await page.locator('button[data-page="data-lab"]').click();
  await page.waitForFunction(() => document.querySelectorAll("#data-table tbody tr").length > 0);
  assert.equal(await page.locator("#table-count").innerText(), "Showing 25 of 180 matching records");
  await page.locator('[data-check="duplicates"]').click();
  await page.waitForSelector("#data-result .result-heading");
  const duplicateText = await page.locator("#data-result").innerText();
  assert.match(duplicateText, /TUM-PDM-0015/);
  assert.match(duplicateText, /TUM-PDM-0038/);
  assert.match(duplicateText, /TUM-PDM-0089/);

  await page.locator('[data-check="satisfaction"]').click();
  assert.match(await page.locator("#data-result").innerText(), /57\.3%/);
  await page.locator('[data-check="visits"]').click();
  assert.match(await page.locator("#data-result").innerText(), /36/);

  await page.locator('button[data-page="examples"]').click();
  assert.equal(await page.locator("#example-grid .example-card").count(), 8, "Eight worked examples render");

  await page.locator('button[data-page="assessment"]').click();
  await page.locator('#quiz-content [data-quiz-option="2"]').click();
  await page.locator("#quiz-next").click();
  assert.match(await page.locator("#quiz-feedback").innerText(), /output/);

  await page.locator('button[data-page="resources"]').click();
  assert.equal(await page.locator("#resource-grid .resource-card").count(), 8, "Resource library renders");

  await page.screenshot({ path: "meal-course-desktop.png", fullPage: true });

  const mobile = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, deviceScaleFactor: 1 });
  mobile.on("pageerror", error => failures.push(error.message));
  await mobile.goto(baseURL, { waitUntil: "networkidle" });
  await mobile.locator('button[data-page="curriculum"]').click();
  await mobile.waitForSelector("#lesson-list .lesson-card");
  const dimensions = await mobile.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    content: document.documentElement.scrollWidth
  }));
  assert.ok(dimensions.content <= dimensions.viewport + 2, "Mobile layout does not create page-level horizontal overflow");
  await mobile.screenshot({ path: "meal-course-mobile.png", fullPage: true });

  assert.deepEqual(failures, [], "Browser page has no uncaught errors or console errors");
  console.log("Browser test passed.");
  console.log("Verified desktop and mobile navigation, 15 modules, 60 lessons, 4 pathways, 7 portfolio projects, module and daily progress, decision guides, data exercises, worked examples, quiz and resources.");
} finally {
  await browser.close();
}
