(() => {
  "use strict";

  const CONTENT_URL = "data/course-content.json";
  const DATA_FILES = {
    baseline: "data/household_baseline.csv",
    pdmRaw: "data/post_distribution_monitoring_raw.csv",
    pdmReference: "data/post_distribution_monitoring_reference.csv",
    visits: "data/field_monitoring_visits.csv",
    feedback: "data/community_feedback_log.csv"
  };
  const PROGRESS_KEY = "mealFieldLabProgressV1";
  const QUIZ_KEY = "mealFieldLabQuizV1";
  const MODULE_PROGRESS_KEY = "mealFieldLabModuleProgressV1";
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const escapeHTML = (value) => String(value ?? "").replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[char]));
  const safeText = (value) => String(value ?? "");
  let content = null;
  let datasets = {};
  let progress = loadProgress();
  let activeQuizIndex = 0;
  let quizAnswers = loadQuiz();
  let quizChecked = {};
  let moduleProgress = loadModuleProgress();
  let toastTimer = null;

  function loadProgress() {
    try {
      const parsed = JSON.parse(localStorage.getItem(PROGRESS_KEY) || "[]");
      return Array.isArray(parsed) ? parsed.filter(n => Number.isInteger(n) && n >= 1 && n <= 20) : [];
    } catch {
      return [];
    }
  }

  function saveProgress() {
    try { localStorage.setItem(PROGRESS_KEY, JSON.stringify(progress)); } catch {}
  }

  function loadQuiz() {
    try {
      const parsed = JSON.parse(localStorage.getItem(QUIZ_KEY) || "{}");
      return parsed && typeof parsed === "object" ? parsed : {};
    } catch {
      return {};
    }
  }

  function saveQuiz() {
    try { localStorage.setItem(QUIZ_KEY, JSON.stringify(quizAnswers)); } catch {}
  }

  function loadModuleProgress() {
    try {
      const parsed = JSON.parse(localStorage.getItem(MODULE_PROGRESS_KEY) || "[]");
      return Array.isArray(parsed) ? parsed.filter(id => typeof id === "string" && /^M(0[1-9]|1[0-5])$/.test(id)) : [];
    } catch { return []; }
  }

  function saveModuleProgress() {
    try { localStorage.setItem(MODULE_PROGRESS_KEY, JSON.stringify(moduleProgress)); } catch {}
  }

  function showToast(message) {
    const toast = $("#toast");
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("show"), 2500);
  }

  function setPage(pageName) {
    const pageTitles = {
      overview: "Course overview",
      programme: "Full curriculum",
      curriculum: "20 day intensive",
      projects: "Portfolio projects",
      decisions: "Decision centre",
      "data-lab": "MEAL data laboratory",
      examples: "Worked examples",
      assessment: "Knowledge check",
      resources: "Resource library"
    };
    $$(".page-section").forEach(section => section.classList.toggle("active", section.id === "page-" + pageName));
    $$(".nav-item").forEach(button => button.classList.toggle("active", button.dataset.page === pageName));
    $("#topbar-page-title").textContent = pageTitles[pageName] || "Course overview";
    window.location.hash = pageName === "overview" ? "overview" : pageName;
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function completionPercent() {
    return Math.round((progress.length / 20) * 100);
  }

  function renderProgress() {
    const percent = completionPercent();
    $("#sidebar-progress-value").textContent = percent + "%";
    $("#sidebar-progress-bar").style.width = percent + "%";
    $("#sidebar-progress-caption").textContent = progress.length + " of 20 learning days complete";
    $("#overview-progress-value").textContent = percent + "%";
    $("#overview-progress-count").textContent = progress.length + " of 20 days completed";
    $("#overview-progress-bar").style.width = percent + "%";
  }


  function renderLearningPathways() {
    const host = $("#pathway-grid");
    if (!host) return;
    host.innerHTML = content.pathways.map(pathway => `
      <article class="pathway-card">
        <span class="module-code">${escapeHTML(pathway.id.toUpperCase())} PATHWAY</span>
        <h3>${escapeHTML(pathway.title)}</h3>
        <p>${escapeHTML(pathway.audience)}</p>
        <p class="pathway-pace">${escapeHTML(pathway.pace)}</p>
        <p><strong>Entry:</strong> ${escapeHTML(pathway.entry)}</p>
        <p class="pathway-sequence"><strong>Sequence:</strong> ${escapeHTML(pathway.sequence)}</p>
        <p><strong>Completion:</strong> ${escapeHTML(pathway.completion)}</p>
      </article>`).join("");
  }

  function renderModuleProgress() {
    const total = content.modules.length;
    const completed = moduleProgress.length;
    const percent = total ? Math.round(completed / total * 100) : 0;
    const count = $("#module-progress-count");
    const value = $("#module-progress-value");
    const bar = $("#module-progress-bar");
    if (count) count.textContent = completed + " of " + total + " modules completed";
    if (value) value.textContent = percent + "%";
    if (bar) bar.style.width = percent + "%";
  }

  function renderModules(level = "all", search = "") {
    const query = search.trim().toLowerCase();
    const filtered = content.modules.filter(module => {
      const levelMatch = level === "all" || module.level === level;
      const searchText = [module.id,module.title,module.summary,module.levelLabel,...module.outcomes,...module.frameworks,...module.tools,...module.lessons.flatMap(lesson => [lesson.title,lesson.focus,lesson.practice,lesson.evidence])].join(" ").toLowerCase();
      return levelMatch && (!query || searchText.includes(query));
    });
    const host = $("#module-grid");
    if (!filtered.length) {
      host.innerHTML = '<div class="panel empty-state"><strong>No matching modules</strong><p>Try another search phrase or select all levels.</p></div>';
      return;
    }
    host.innerHTML = filtered.map(module => `
      <article class="module-card ${moduleProgress.includes(module.id) ? "completed" : ""}">
        <div class="module-card-top"><span class="module-code">${escapeHTML(module.id)}</span><span class="module-level">${escapeHTML(module.levelLabel)}</span></div>
        <h3>${escapeHTML(module.title)}</h3>
        <p>${escapeHTML(module.summary)}</p>
        <div class="module-meta">${escapeHTML(String(module.hours))} learning hours · ${escapeHTML(module.prerequisites)}</div>
        <strong class="module-meta">Learning outcomes</strong>
        <ul class="module-outcomes">${module.outcomes.map(item => `<li>${escapeHTML(item)}</li>`).join("")}</ul>
        <details>
          <summary>Explore ${module.lessons.length} lessons, practice tasks and evidence</summary>
          ${module.lessons.map((lesson,index) => `<div class="module-lesson"><h4>${escapeHTML(module.id + "." + (index+1) + " " + lesson.title)}</h4><p><strong>Concepts:</strong> ${escapeHTML(lesson.focus)}</p><p><strong>Practice:</strong> ${escapeHTML(lesson.practice)}</p><p><strong>Evidence:</strong> ${escapeHTML(lesson.evidence)}</p></div>`).join("")}
          <div class="module-lesson"><h4>Module assessment</h4><p>${escapeHTML(module.assessment)}</p></div>
        </details>
        <label class="module-complete"><input type="checkbox" data-complete-module="${escapeHTML(module.id)}" ${moduleProgress.includes(module.id) ? "checked" : ""}> Mark module complete after producing and reviewing its evidence</label>
      </article>`).join("");
  }

  function setModuleComplete(moduleId, isComplete) {
    moduleProgress = isComplete
      ? [...new Set([...moduleProgress,moduleId])].sort()
      : moduleProgress.filter(id => id !== moduleId);
    saveModuleProgress();
    renderModuleProgress();
    renderModules($("#module-filter .segment.active")?.dataset.level || "all",$("#module-search").value);
    showToast(isComplete ? moduleId + " marked complete." : moduleId + " marked incomplete.");
  }

  function renderPortfolioProjects() {
    const host = $("#project-grid");
    if (!host) return;
    host.innerHTML = content.portfolioProjects.map(project => `
      <article class="project-card">
        <div class="project-card-top"><span class="project-code">${escapeHTML(project.id)}</span><span class="module-level">${escapeHTML(project.level)}</span></div>
        <h3>${escapeHTML(project.title)}</h3>
        <div class="project-meta">${escapeHTML(String(project.hours))} portfolio hours · Modules ${escapeHTML(project.modules.join(", "))}</div>
        <p>${escapeHTML(project.summary)}</p>
        <div class="project-question">${escapeHTML(project.question)}</div>
        <details><summary>View project workflow and deliverables</summary>
          <h4>Work sequence</h4><ol>${project.tasks.map(task => `<li>${escapeHTML(task)}</li>`).join("")}</ol>
          <h4>Required deliverables</h4><ul>${project.deliverables.map(item => `<li>${escapeHTML(item)}</li>`).join("")}</ul>
        </details>
        <div class="project-assessment"><h4>Assessment focus</h4><p>${escapeHTML(project.assessment)}</p></div>
      </article>`).join("");
  }

  function renderWeekOverview() {
    $("#week-overview").innerHTML = content.weeks.map(week => `
      <article class="week-card" role="button" tabindex="0" data-open-week="${week.number}">
        <div class="week-card-top"><span class="week-num">WEEK 0${week.number}</span><span class="week-tag">DAYS ${escapeHTML(week.days)}</span></div>
        <h3>${escapeHTML(week.title)}</h3>
        <p>${escapeHTML(week.subtitle)}</p>
        <span class="week-days">${escapeHTML(week.output)}</span>
      </article>`).join("");
  }

  function renderLessons(filterWeek = "all", search = "") {
    const query = search.trim().toLowerCase();
    const filtered = content.days.filter(day => {
      const weekMatch = filterWeek === "all" || String(day.week) === String(filterWeek);
      const searchText = [day.title, day.focus, day.purpose, day.deliverable, ...(day.tasks || [])].join(" ").toLowerCase();
      return weekMatch && (!query || searchText.includes(query));
    });
    const host = $("#lesson-list");
    if (!filtered.length) {
      host.innerHTML = '<div class="panel empty-state"><strong>No matching missions</strong><p>Try another search phrase or select all weeks.</p></div>';
      return;
    }
    host.innerHTML = filtered.map(day => `
      <article class="lesson-card ${progress.includes(day.day) ? "completed" : ""}">
        <div class="lesson-number">${String(day.day).padStart(2,"0")}</div>
        <div class="lesson-main">
          <div class="lesson-meta"><span>WEEK 0${day.week}</span><span>•</span><span>${escapeHTML(day.focus)}</span></div>
          <h3>${escapeHTML(day.title)}</h3>
          <p>${escapeHTML(day.purpose)}</p>
        </div>
        <div class="lesson-actions">
          <button class="lesson-open" data-open-day="${day.day}">Open mission</button>
          <input class="lesson-check" type="checkbox" aria-label="Mark day ${day.day} complete" data-complete-day="${day.day}" ${progress.includes(day.day) ? "checked" : ""}>
        </div>
      </article>`).join("");
  }

  function openLesson(dayNumber) {
    const day = content.days.find(item => item.day === Number(dayNumber));
    if (!day) return;
    $("#lesson-dialog-content").innerHTML = `
      <div class="dialog-week">WEEK 0${day.week} / DAY ${String(day.day).padStart(2,"0")}</div>
      <h2>${escapeHTML(day.title)}</h2>
      <p>${escapeHTML(day.purpose)}</p>
      <h3>Mission tasks</h3>
      <ul>${day.tasks.map(task => `<li>${escapeHTML(task)}</li>`).join("")}</ul>
      <div class="deliverable-box"><span>REQUIRED DELIVERABLE</span><strong>${escapeHTML(day.deliverable)}</strong></div>
      <h3>Debrief question</h3>
      <p>${escapeHTML(day.question)}</p>
      <div class="dialog-actions">
        <label><input id="dialog-complete" type="checkbox" ${progress.includes(day.day) ? "checked" : ""}> Mark this day complete</label>
        <a class="inline-link" href="https://github.com/collins-muchiri/humanitarian-meal-bootcamp/blob/main/curriculum/DAY_TASK_BREAKDOWNS.md" target="_blank" rel="noopener">Full task breakdown ↗</a>
      </div>`;
    $("#dialog-complete").addEventListener("change", event => setComplete(day.day, event.target.checked));
    const dialog = $("#lesson-dialog");
    if (typeof dialog.showModal === "function") dialog.showModal();
    else showToast("Your browser does not support the lesson dialog. Use the full curriculum link.");
  }

  function setComplete(dayNumber, isComplete) {
    const day = Number(dayNumber);
    progress = isComplete
      ? [...new Set([...progress, day])].sort((a,b) => a-b)
      : progress.filter(n => n !== day);
    saveProgress();
    renderProgress();
    renderLessons($("#week-filter .segment.active")?.dataset.week || "all", $("#lesson-search").value);
    const dialogCheck = $("#dialog-complete");
    if (dialogCheck && Number($("#lesson-dialog-content .dialog-week")?.textContent.match(/DAY (\d+)/)?.[1]) === day) {
      dialogCheck.checked = isComplete;
    }
    showToast(isComplete ? "Day " + day + " marked complete." : "Day " + day + " marked incomplete.");
  }

  function renderGuides(search = "") {
    const query = search.trim().toLowerCase();
    const guides = content.guides.filter(guide => [guide.id,guide.title,guide.area,guide.trigger,guide.default,guide.escalate,...guide.tags].join(" ").toLowerCase().includes(query));
    $("#decision-grid").innerHTML = guides.length ? guides.map(guide => `
      <details class="decision-card">
        <summary>
          <span class="decision-id">${escapeHTML(guide.id)}</span>
          <span class="decision-summary-text"><strong>${escapeHTML(guide.title)}</strong><small>${escapeHTML(guide.area)} · ${escapeHTML(guide.trigger)}</small></span>
          <span class="decision-toggle" aria-hidden="true">+</span>
        </summary>
        <div class="decision-body">
          <section><h4>Recommended default</h4><p>${escapeHTML(guide.default)}</p></section>
          <section><h4>Escalation rule</h4><p>${escapeHTML(guide.escalate)}</p></section>
          <section><h4>Evidence to file</h4><p>${escapeHTML(guide.evidence)}</p></section>
          <div class="decision-tags">${guide.tags.map(tag => `<span>${escapeHTML(tag)}</span>`).join("")}</div>
        </div>
      </details>`).join("") : '<div class="panel empty-state"><strong>No matching guides</strong><p>Try a different search term.</p></div>';
  }

  function renderExamples() {
    $("#example-grid").innerHTML = content.examples.map(example => `
      <article class="example-card">
        <span class="example-id">${escapeHTML(example.id)}</span>
        <h3>${escapeHTML(example.title)}</h3>
        <p>${escapeHTML(example.focus)}</p>
        <div class="example-result">${escapeHTML(example.result)}</div>
        <p class="example-lesson"><strong>Key lesson:</strong> ${escapeHTML(example.lesson)}</p>
      </article>`).join("");
  }

  function renderResources() {
    $("#resource-grid").innerHTML = content.resources.map((item,index) => `
      <a class="resource-card" href="${escapeHTML(item.url)}" target="_blank" rel="noopener">
        <span class="resource-mark">${String(index+1).padStart(2,"0")}</span>
        <span class="resource-text"><strong>${escapeHTML(item.title)}</strong><small>${escapeHTML(item.type)} · ${escapeHTML(item.detail)}</small></span>
      </a>`).join("");
    $("#reference-grid").innerHTML = content.references.map(item => `
      <a class="reference-card" href="${escapeHTML(item.url)}" target="_blank" rel="noopener">
        <strong>${escapeHTML(item.title)}</strong><span>${escapeHTML(item.publisher)} ↗</span>
      </a>`).join("");
  }

  function renderQuiz() {
    const item = content.quiz[activeQuizIndex];
    const storedAnswer = quizAnswers[activeQuizIndex];
    const checked = quizChecked[activeQuizIndex] === true;
    $("#quiz-progress").textContent = "Question " + (activeQuizIndex + 1) + " of " + content.quiz.length;
    $("#quiz-progress-bar").style.width = ((activeQuizIndex + 1) / content.quiz.length * 100) + "%";
    $("#quiz-content").innerHTML = `
      <span class="eyebrow">QUESTION ${String(activeQuizIndex + 1).padStart(2,"0")}</span>
      <h2 class="quiz-question">${escapeHTML(item.question)}</h2>
      <div class="quiz-options">
        ${item.options.map((option,index) => {
          const isCorrect = checked && index === item.answer;
          const isWrong = checked && Number(storedAnswer) === index && index !== item.answer;
          return `<button class="quiz-option ${Number(storedAnswer) === index ? "selected" : ""} ${isCorrect ? "correct" : ""} ${isWrong ? "incorrect" : ""}" data-quiz-option="${index}" ${checked ? "disabled" : ""}>
            <span class="option-letter">${String.fromCharCode(65 + index)}</span><span>${escapeHTML(option)}</span>
          </button>`;
        }).join("")}
      </div>`;
    $("#quiz-back").disabled = activeQuizIndex === 0;
    $("#quiz-next").textContent = checked ? (activeQuizIndex === content.quiz.length - 1 ? "View score" : "Next question") : "Check answer";
    if (checked) {
      $("#quiz-feedback").textContent = item.explanation;
      $("#quiz-feedback").className = "quiz-feedback " + (Number(storedAnswer) === item.answer ? "good" : "needs-work");
    } else {
      $("#quiz-feedback").textContent = storedAnswer === undefined ? "Select one answer, then check it." : "Answer selected. Check it when ready.";
      $("#quiz-feedback").className = "quiz-feedback";
    }
    const complete = Object.keys(quizChecked).length === content.quiz.length;
    if (complete) {
      const score = content.quiz.reduce((sum,q,i) => sum + (Number(quizAnswers[i]) === q.answer ? 1 : 0),0);
      $("#quiz-score").hidden = false;
      $("#quiz-score-value").textContent = score + "/" + content.quiz.length;
    } else {
      $("#quiz-score").hidden = true;
    }
  }

  function csvToObjects(csvText) {
    const rows = [];
    let row = [], cell = "", quoted = false;
    for (let i = 0; i < csvText.length; i++) {
      const char = csvText[i];
      if (char === '"') {
        if (quoted && csvText[i + 1] === '"') { cell += '"'; i++; }
        else quoted = !quoted;
      } else if (char === "," && !quoted) {
        row.push(cell); cell = "";
      } else if ((char === "\n" || char === "\r") && !quoted) {
        if (char === "\r" && csvText[i + 1] === "\n") i++;
        row.push(cell); cell = "";
        if (row.some(value => value !== "")) rows.push(row);
        row = [];
      } else {
        cell += char;
      }
    }
    if (cell !== "" || row.length) { row.push(cell); rows.push(row); }
    const headers = rows.shift() || [];
    return rows.map(values => Object.fromEntries(headers.map((header,index) => [header, values[index] ?? ""])));
  }

  async function loadDatasets() {
    const jobs = Object.entries(DATA_FILES).map(async ([key,url]) => {
      const response = await fetch(url);
      if (!response.ok) throw new Error("Could not load " + url + " (" + response.status + ")");
      datasets[key] = csvToObjects(await response.text());
    });
    await Promise.all(jobs);
  }

  function datasetForKey(key) {
    return datasets[key] || [];
  }

  function selectedDataset() {
    const key = $("#dataset-select").value;
    return {
      "baseline": ["Household baseline","baseline"],
      "pdm-raw": ["PDM raw export","pdmRaw"],
      "pdm-reference": ["PDM analysis copy","pdmReference"],
      "visits": ["Field monitoring visits","visits"],
      "feedback": ["Community feedback","feedback"]
    }[key];
  }

  function renderDataset() {
    const [title,key] = selectedDataset();
    const rows = datasetForKey(key);
    $("#table-title").textContent = title;
    $("#table-count").textContent = rows.length + " records";
    const search = $("#table-search").value.trim().toLowerCase();
    const headers = rows.length ? Object.keys(rows[0]) : [];
    const filtered = search ? rows.filter(row => headers.some(header => safeText(row[header]).toLowerCase().includes(search))) : rows;
    $("#dataset-stats").innerHTML = [
      ["Records",rows.length],
      ["Fields",headers.length],
      ["Filtered view",filtered.length],
      ["Source","Synthetic"]
    ].map(([label,value]) => `<div class="data-stat"><span>${escapeHTML(label)}</span><strong>${escapeHTML(value)}</strong></div>`).join("");
    $("#data-table thead").innerHTML = "<tr>" + headers.map(h => "<th>" + escapeHTML(h) + "</th>").join("") + "</tr>";
    $("#data-table tbody").innerHTML = filtered.slice(0,25).map(row => "<tr>" + headers.map(h => "<td>" + escapeHTML(row[h]) + "</td>").join("") + "</tr>").join("");
    if (!rows.length) $("#data-table tbody").innerHTML = '<tr><td>No rows loaded.</td></tr>';
    const shown = Math.min(filtered.length,25);
    $("#table-count").textContent = "Showing " + shown + " of " + filtered.length + " matching records";
  }

  function showResult(title, kpis, note, list = []) {
    $("#data-result").innerHTML = `
      <div class="result-heading"><div><span class="eyebrow">EXERCISE RESULT</span><h3>${escapeHTML(title)}</h3></div><span class="pill pill-green">Browser calculation</span></div>
      <div class="result-kpis">${kpis.map(([value,label]) => `<div class="result-kpi"><strong>${escapeHTML(value)}</strong><span>${escapeHTML(label)}</span></div>`).join("")}</div>
      ${list.length ? '<ul class="result-list">' + list.map(item => "<li>" + escapeHTML(item) + "</li>").join("") + "</ul>" : ""}
      <p class="result-note">${escapeHTML(note)}</p>`;
  }

  function parseISODate(value) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
    const [year,month,day] = value.split("-").map(Number);
    const date = new Date(Date.UTC(year,month-1,day));
    return date.getUTCFullYear() === year && date.getUTCMonth() === month-1 && date.getUTCDate() === day;
  }

  function runCheck(name) {
    const raw = datasetForKey("pdmRaw");
    const reference = datasetForKey("pdmReference");
    if (name === "duplicates") {
      const groups = new Map();
      raw.forEach(row => groups.set(row.submission_id,[...(groups.get(row.submission_id) || []),row]));
      const duplicates = [...groups.entries()].filter(([,records]) => records.length > 1);
      const exact = duplicates.filter(([,records]) => records.every(record => JSON.stringify(record) === JSON.stringify(records[0])));
      const extraRows = duplicates.reduce((sum,[,records]) => sum + records.length - 1,0);
      showResult("Exact duplicate review",[[raw.length,"raw rows"],[groups.size,"unique IDs"],[exact.length,"duplicate IDs"],[extraRows,"extra rows"]],
        "Retain one canonical row in an analysis copy only after comparing every field. This CSV has no submission-created timestamp, so do not claim which row is earliest.",
        exact.map(([id]) => id + " appears twice and both rows are identical."));
    }
    if (name === "dates") {
      const invalid = raw.filter(row => row.interview_date && !parseISODate(row.interview_date));
      const missing = raw.filter(row => !row.interview_date);
      showResult("Interview date validation",[[invalid.length,"invalid dates"],[missing.length,"blank dates"]],
        "The raw source contains an impossible date. Do not infer a replacement from nearby rows. Keep it missing in the analysis copy until source metadata is checked.",
        invalid.map(row => row.submission_id + ": " + row.interview_date));
    }
    if (name === "sizes") {
      const invalid = raw.filter(row => !row.household_size || Number(row.household_size) < 1 || Number(row.household_size) > 20);
      const match = datasets.baseline.find(row => row.household_id === "TUM-BL-0086");
      showResult("Household size range check",[[invalid.length,"outside exercise range"],[match?.household_size || "n/a","baseline value"]],
        "A value of 99 is implausible. The baseline lists 5 for the same household, but the analysis copy marks the change provisional until field verification confirms the household has not changed.",
        invalid.map(row => row.submission_id + ": household_size " + row.household_size));
    }
    if (name === "missing") {
      const missing = raw.flatMap(row => Object.entries(row).filter(([key,value]) => value === "").map(([key]) => row.submission_id + ": " + key));
      showResult("Missing field review",[[missing.length,"blank cells"],[new Set(missing.map(x => x.split(":")[1]?.trim())).size,"affected fields"]],
        "Do not impute satisfaction or feedback awareness from context or from an earlier baseline response. Keep missing values visible and document their effect on denominators.",
        missing);
    }
    if (name === "communities") {
      const baselineMap = new Map(datasets.baseline.map(row => [row.household_id,row.community]));
      const firstBySubmission = new Map();
      raw.forEach(row => { if (!firstBySubmission.has(row.submission_id)) firstBySubmission.set(row.submission_id,row); });
      const normalize = value => value === "River Bend" ? "Riverbend C" : value;
      const uniqueRows = [...firstBySubmission.values()];
      const mismatch = uniqueRows.filter(row => baselineMap.has(row.household_id) && baselineMap.get(row.household_id) !== normalize(row.community));
      const householdLocations = new Map();
      uniqueRows.forEach(row => {
        const set = householdLocations.get(row.household_id) || new Set();
        set.add(normalize(row.community));
        householdLocations.set(row.household_id,set);
      });
      const multiple = [...householdLocations.entries()].filter(([,locations]) => locations.size > 1);
      showResult("Community consistency check",[[mismatch.length + " / " + uniqueRows.length,"PDM rows differ from baseline"],[multiple.length,"household IDs across communities"],["1","label variation normalised"]],
        "Map the River Bend spelling variation to Riverbend C only in the analysis copy and log it. The other mismatches require investigation for movement, ID error or wrong location. Do not overwrite automatically.",
        mismatch.slice(0,10).map(row => row.submission_id + " / " + row.household_id + ": PDM " + row.community + ", baseline " + baselineMap.get(row.household_id)));
    }
    if (name === "satisfaction") {
      const valid = reference.filter(row => row.received_assistance === "Yes" && row.overall_satisfaction && row.overall_satisfaction !== "Not applicable");
      const categories = ["Very satisfied","Satisfied","Neither","Dissatisfied","Very dissatisfied"];
      const byCommunity = new Map();
      valid.forEach(row => {
        const community = row.community === "River Bend" ? "Riverbend C" : row.community;
        const entry = byCommunity.get(community) || {n:0,counts:Object.fromEntries(categories.map(c => [c,0]))};
        entry.n++; entry.counts[row.overall_satisfaction] = (entry.counts[row.overall_satisfaction] || 0) + 1;
        byCommunity.set(community,entry);
      });
      const positive = valid.filter(row => row.overall_satisfaction === "Satisfied" || row.overall_satisfaction === "Very satisfied").length;
      const rows = [...byCommunity.entries()].map(([name,value]) => name + ": " + value.counts["Satisfied"] + " satisfied, " + value.counts["Very satisfied"] + " very satisfied, n=" + value.n);
      showResult("PDM satisfaction analysis",[[valid.length,"valid responses"],[positive,"satisfied or very satisfied"],[(100*positive/valid.length).toFixed(1)+"%","positive response share"]],
        "The calculation excludes non-receipt, Not applicable and missing satisfaction. It is descriptive of this synthetic PDM sample, not a population estimate. The community comparisons require the unresolved consistency issues to be considered.",
        rows);
    }
    if (name === "visits") {
      const visits = datasetForKey("visits");
      const counts = visits.reduce((acc,row) => (acc[row.visit_status] = (acc[row.visit_status] || 0) + 1,acc),{});
      const actions = visits.filter(row => row.action_required === "Yes").length;
      showResult("Field monitoring completion",[[visits.length,"planned visit records"],[counts["Completed"] || 0,"completed"],[counts["Completed with limitations"] || 0,"with limitations"],[counts["Not completed"] || 0,"not completed"]],
        actions + " visits have action_required = Yes. A missed visit is a monitoring coverage gap, not a completed observation. Record the access or operational reason and any safe alternative method.",
        ["Action required: " + actions,"Not fully completed: " + ((counts["Completed with limitations"] || 0) + (counts["Not completed"] || 0))]);
    }
    if (name === "feedback") {
      const feedback = datasetForKey("feedback");
      const status = feedback.reduce((acc,row) => (acc[row.status] = (acc[row.status] || 0) + 1,acc),{});
      const categories = feedback.reduce((acc,row) => (acc[row.broad_category] = (acc[row.broad_category] || 0) + 1,acc),{});
      showResult("Community feedback status",[[feedback.length,"records"],[status["Closed"] || 0,"closed"],[status["Referred through approved pathway"] || 0,"referred"],[(status["In progress"] || 0) + (status["Pending response"] || 0),"open"]],
        "Referred cases are not closed cases. The routine register contains broad categories and status only. Sensitive case details belong in the authorised restricted system.",
        Object.entries(categories).map(([category,count]) => category + ": " + count));
    }
  }

  function exportCurrentDataset() {
    const [title,key] = selectedDataset();
    const rows = datasetForKey(key);
    if (!rows.length) return showToast("Dataset is not loaded.");
    const headers = Object.keys(rows[0]);
    const csv = [headers.join(","), ...rows.map(row => headers.map(h => {
      const value = safeText(row[h]);
      return /[",\n\r]/.test(value) ? '"' + value.replace(/"/g,'""') + '"' : value;
    }).join(","))].join("\r\n");
    const blob = new Blob([csv],{type:"text/csv;charset=utf-8"});
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = title.toLowerCase().replace(/[^a-z0-9]+/g,"_") + ".csv";
    document.body.appendChild(anchor); anchor.click(); anchor.remove();
    URL.revokeObjectURL(url);
    showToast("Dataset export prepared in your browser.");
  }

  function bindEvents() {
    $$(".nav-item").forEach(button => button.addEventListener("click",() => setPage(button.dataset.page)));
    $$("[data-page-link]").forEach(link => link.addEventListener("click",event => {event.preventDefault();setPage(link.dataset.pageLink);}));
    $$("[data-go]").forEach(button => button.addEventListener("click",() => setPage(button.dataset.go)));
    $("#week-overview").addEventListener("click",event => {
      const card = event.target.closest("[data-open-week]");
      if (!card) return;
      setPage("curriculum");
      $$("#week-filter .segment").forEach(b => b.classList.toggle("active",b.dataset.week === card.dataset.openWeek));
      renderLessons(card.dataset.openWeek,$("#lesson-search").value);
    });
    $("#week-overview").addEventListener("keydown",event => {
      if ((event.key === "Enter" || event.key === " ") && event.target.matches("[data-open-week]")) {
        event.preventDefault(); event.target.click();
      }
    });
    $("#module-filter").addEventListener("click",event => {
      const button = event.target.closest("[data-level]");
      if (!button) return;
      $$("#module-filter .segment").forEach(b => b.classList.toggle("active",b === button));
      renderModules(button.dataset.level,$("#module-search").value);
    });
    $("#module-search").addEventListener("input",() => renderModules($("#module-filter .segment.active")?.dataset.level || "all",$("#module-search").value));
    $("#module-grid").addEventListener("change",event => {
      const input = event.target.closest("[data-complete-module]");
      if (input) setModuleComplete(input.dataset.completeModule,input.checked);
    });
    $("#week-filter").addEventListener("click",event => {
      const button = event.target.closest("[data-week]");
      if (!button) return;
      $$("#week-filter .segment").forEach(b => b.classList.toggle("active",b === button));
      renderLessons(button.dataset.week,$("#lesson-search").value);
    });
    $("#lesson-search").addEventListener("input",() => renderLessons($("#week-filter .segment.active")?.dataset.week || "all",$("#lesson-search").value));
    $("#lesson-list").addEventListener("click",event => {
      const open = event.target.closest("[data-open-day]");
      if (open) openLesson(open.dataset.openDay);
    });
    $("#lesson-list").addEventListener("change",event => {
      const input = event.target.closest("[data-complete-day]");
      if (input) setComplete(Number(input.dataset.completeDay),input.checked);
    });
    $("#decision-search").addEventListener("input",() => renderGuides($("#decision-search").value));
    $("#global-search").addEventListener("input",event => {
      const q = event.target.value.trim();
      if (!q) return;
      const normalized = q.toLowerCase();
      const moduleMatch = content.modules.some(module => (module.title + " " + module.summary + " " + module.lessons.map(lesson => lesson.title).join(" ")).toLowerCase().includes(normalized));
      const projectMatch = content.portfolioProjects.some(project => (project.title + " " + project.summary).toLowerCase().includes(normalized));
      const dayMatch = content.days.find(day => (day.title + " " + day.focus).toLowerCase().includes(normalized));
      const guideMatch = content.guides.some(guide => (guide.title + " " + guide.area).toLowerCase().includes(normalized));
      if (moduleMatch) {
        setPage("programme");
        $("#module-search").value = q;
        renderModules($("#module-filter .segment.active")?.dataset.level || "all",q);
      } else if (projectMatch) {
        setPage("projects");
      } else if (dayMatch) {
        setPage("curriculum");
        $("#lesson-search").value = q;
        renderLessons("all",q);
      } else if (guideMatch) {
        setPage("decisions");
        $("#decision-search").value = q;
        renderGuides(q);
      }
    });
    $("#reset-progress").addEventListener("click",() => {
      if (!window.confirm("Reset this browser's course completion and quiz answers?")) return;
      progress = []; moduleProgress = []; quizAnswers = {}; quizChecked = {}; activeQuizIndex = 0;
      saveProgress(); saveModuleProgress(); saveQuiz(); renderProgress(); renderLessons(); renderModules(); renderModuleProgress(); renderQuiz();
      showToast("Local course progress has been reset.");
    });
    $("#dataset-select").addEventListener("change",renderDataset);
    $("#table-search").addEventListener("input",renderDataset);
    $("#export-current").addEventListener("click",exportCurrentDataset);
    $$(".exercise-card").forEach(button => button.addEventListener("click",() => {
      $$(".exercise-card").forEach(card => card.classList.toggle("active",card === button));
      runCheck(button.dataset.check);
    }));
    $("#quiz-content").addEventListener("click",event => {
      const option = event.target.closest("[data-quiz-option]");
      if (!option || quizChecked[activeQuizIndex]) return;
      quizAnswers[activeQuizIndex] = Number(option.dataset.quizOption);
      saveQuiz();
      renderQuiz();
    });
    $("#quiz-next").addEventListener("click",() => {
      if (!quizChecked[activeQuizIndex]) {
        if (quizAnswers[activeQuizIndex] === undefined) return showToast("Choose an answer first.");
        quizChecked[activeQuizIndex] = true;
        renderQuiz();
        return;
      }
      if (activeQuizIndex === content.quiz.length - 1) {
        const score = content.quiz.reduce((sum,q,i) => sum + (Number(quizAnswers[i]) === q.answer ? 1 : 0),0);
        $("#quiz-feedback").textContent = "Self-check complete. Score: " + score + " out of " + content.quiz.length + ". Review the explanations and repeat any topic that needs practice.";
        return;
      }
      activeQuizIndex++;
      renderQuiz();
    });
    $("#quiz-back").addEventListener("click",() => {
      if (activeQuizIndex > 0) { activeQuizIndex--; renderQuiz(); }
    });
    $("#quiz-restart").addEventListener("click",() => {
      activeQuizIndex = 0; quizAnswers = {}; quizChecked = {}; saveQuiz(); renderQuiz();
    });
    document.addEventListener("keydown",event => {
      if (event.key === "/" && !["INPUT","TEXTAREA","SELECT"].includes(document.activeElement.tagName)) {
        event.preventDefault(); $("#global-search").focus();
      }
      if (event.key === "Escape" && $("#lesson-dialog").open) $("#lesson-dialog").close();
    });
  }

  async function init() {
    try {
      const response = await fetch(CONTENT_URL);
      if (!response.ok) throw new Error("Course content could not be loaded.");
      content = await response.json();
      renderWeekOverview();
      renderLearningPathways();
      renderModules();
      renderModuleProgress();
      renderPortfolioProjects();
      renderLessons();
      renderGuides();
      renderExamples();
      renderResources();
      renderQuiz();
      renderProgress();
      bindEvents();
      try {
        await loadDatasets();
        renderDataset();
      } catch (error) {
        $("#data-result").innerHTML = '<p class="result-note">Data files could not be loaded. Check that the website data folder was deployed. ' + escapeHTML(error.message) + '</p>';
      }
      const initialPage = window.location.hash.replace("#","");
      if (["programme","curriculum","projects","decisions","data-lab","examples","assessment","resources"].includes(initialPage)) setPage(initialPage);
    } catch (error) {
      document.querySelector("main").innerHTML = '<div class="panel empty-state"><strong>Course could not be loaded</strong><p>' + escapeHTML(error.message) + '</p></div>';
    }
  }

  document.addEventListener("DOMContentLoaded",init);
})();