import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { spawnSync } from "node:child_process";

const root = process.cwd();
const read = (path) => readFileSync(join(root, path), "utf8");
const html = read("website/index.html");
const css = read("website/assets/css/styles.css");
const js = read("website/assets/js/app.js");
const course = JSON.parse(read("website/data/course-content.json"));

assert.match(html, /id="main-content"/, "Main landmark is present");
assert.match(html, /id="page-data-lab"/, "Data laboratory page is present");
assert.match(html, /id="page-curriculum"/, "20-day intensive page is present");
assert.match(html, /id="page-programme"/, "Full curriculum page is present");
assert.match(html, /id="page-projects"/, "Portfolio projects page is present");
assert.match(js, /function renderModules/, "Module catalogue renderer is present");
assert.match(js, /function renderPortfolioProjects/, "Portfolio project renderer is present");
assert.match(html, /id="page-decisions"/, "Decision centre is present");
assert.ok(existsSync(join(root, "website/assets/css/styles.css")), "Stylesheet exists");
assert.ok(existsSync(join(root, "website/assets/js/app.js")), "Application script exists");

assert.equal(course.weeks.length, 4, "Four intensive programme weeks are defined");
assert.equal(course.modules.length, 15, "Fifteen progressive modules are defined");
assert.equal(course.modules.reduce((sum,module) => sum + module.lessons.length, 0), 60, "Sixty module lessons are defined");
assert.equal(course.pathways.length, 4, "Four learner pathways are defined");
assert.equal(course.portfolioProjects.length, 7, "Seven portfolio projects are defined");
assert.equal(course.modules.reduce((sum,module) => sum + module.hours, 0), 204, "Module learning hours total 204");
assert.equal(course.portfolioProjects.reduce((sum,project) => sum + project.hours, 0), 36, "Portfolio hours total 36");
assert.equal(course.meta.hours, 240, "Full curriculum workload is 240 hours");
assert.equal(course.days.length, 20, "Twenty daily missions are defined");
assert.equal(course.guides.length, 10, "Ten decision guides are defined");
assert.equal(course.examples.length, 8, "Eight worked examples are defined");
assert.equal(course.quiz.length, 10, "Ten knowledge check questions are defined");

function parseCsv(path) {
  const lines = read(path).trim().split(/\r?\n/);
  const headers = lines[0].split(",");
  return lines.slice(1).map(line => {
    const values = line.split(",");
    return Object.fromEntries(headers.map((header, index) => [header, values[index] ?? ""]));
  });
}

const baseline = parseCsv("website/data/household_baseline.csv");
const pdmRaw = parseCsv("website/data/post_distribution_monitoring_raw.csv");
const pdmReference = parseCsv("website/data/post_distribution_monitoring_reference.csv");
const visits = parseCsv("website/data/field_monitoring_visits.csv");
const feedback = parseCsv("website/data/community_feedback_log.csv");

assert.equal(baseline.length, 180, "Baseline row count");
assert.equal(pdmRaw.length, 123, "Raw PDM row count");
assert.equal(new Set(pdmRaw.map(row => row.submission_id)).size, 120, "Raw PDM unique submission IDs");
assert.equal(pdmReference.length, 120, "PDM analysis copy row count");
assert.equal(new Set(pdmReference.map(row => row.submission_id)).size, 120, "PDM analysis copy has unique submission IDs");
assert.equal(visits.length, 90, "Field visit row count");
assert.equal(feedback.length, 65, "Feedback row count");

const duplicateGroups = new Map();
for (const row of pdmRaw) {
  const group = duplicateGroups.get(row.submission_id) ?? [];
  group.push(row);
  duplicateGroups.set(row.submission_id, group);
}
const duplicates = [...duplicateGroups.values()].filter(group => group.length > 1);
assert.equal(duplicates.length, 3, "Three duplicate submission IDs");
assert.ok(duplicates.every(group => group.every(row => JSON.stringify(row) === JSON.stringify(group[0]))), "Duplicate rows are exact matches");

const validSatisfaction = pdmReference.filter(row =>
  row.received_assistance === "Yes" &&
  row.overall_satisfaction !== "" &&
  row.overall_satisfaction !== "Not applicable"
);
const positiveSatisfaction = validSatisfaction.filter(row =>
  row.overall_satisfaction === "Satisfied" || row.overall_satisfaction === "Very satisfied"
);
assert.equal(validSatisfaction.length, 110, "Valid satisfaction denominator");
assert.equal(positiveSatisfaction.length, 63, "Positive satisfaction numerator");

const visitCounts = visits.reduce((counts, row) => {
  counts[row.visit_status] = (counts[row.visit_status] ?? 0) + 1;
  return counts;
}, {});
assert.equal(visitCounts["Completed"], 28);
assert.equal(visitCounts["Completed with limitations"], 26);
assert.equal(visitCounts["Not completed"], 36);
assert.equal(visits.filter(row => row.action_required === "Yes").length, 44);

const feedbackCounts = feedback.reduce((counts, row) => {
  counts[row.status] = (counts[row.status] ?? 0) + 1;
  return counts;
}, {});
assert.equal(feedbackCounts["Closed"], 37);
assert.equal(feedbackCounts["Referred through approved pathway"], 14);
assert.equal(feedbackCounts["In progress"], 8);
assert.equal(feedbackCounts["Pending response"], 6);

const syntaxCheck = spawnSync(process.execPath, ["--check", "website/assets/js/app.js"], { encoding: "utf8" });
assert.equal(syntaxCheck.status, 0, "Application JavaScript syntax is valid: " + syntaxCheck.stderr);

assert.match(js, /localStorage/, "Progress is stored locally in the browser");
assert.match(js, /new Blob/, "Data export is implemented");
assert.match(css, /prefers-reduced-motion/, "Reduced motion preference is supported");
assert.match(css, /max-width: 620px/, "Mobile responsive layout is present");

const scanned = [html, css, js, read("website/data/course-content.json"), read("curriculum/MASTER_CURRICULUM.md"), read("curriculum/LEARNING_PATHWAYS.md"), read("curriculum/PORTFOLIO_PROJECTS.md"), read("curriculum/ASSESSMENT_FRAMEWORK.md")].join("\n");
assert.doesNotMatch(scanned, /[\u2010-\u2015\u2212]/, "Site source has no typographic dash characters");

console.log("Website smoke test passed.");
console.log("Verified: 15 modules, 60 lessons, 4 pathways, 7 projects, 240 learning hours and the retained 4-week / 20-day intensive.");
console.log("Verified: 10 decision guides, 8 worked examples and 10 knowledge check questions.");
console.log("Verified datasets: baseline 180, raw PDM 123 / 120 unique, analysis PDM 120, visits 90, feedback 65.");
console.log("Verified results: satisfaction 63 / 110, visits 28 / 26 / 36, feedback 37 / 14 / 8 / 6.");
