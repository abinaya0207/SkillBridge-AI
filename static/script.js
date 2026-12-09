
// SIDEBAR NAVIGATION

const pages = document.querySelectorAll(".page");

const navigationLinks =
    document.querySelectorAll(".nav-link");

const pageTitle =
    document.getElementById("page-title");

const workspace =
    document.querySelector(".workspace");


const titles = {
    dashboard: "Dashboard",
    analyzer: "Resume Analyzer",
    skills: "Skill Gap Analysis",
    insights: "AI Insights",
    projects: "Portfolio Projects",
    roadmap: "Learning Roadmap",
    interview: "Interview Preparation",
    history: "Analysis History",
    details: "Resume Details"
};


function showPage(pageId) {

    const selectedPage =
        document.getElementById(pageId);

    if (!selectedPage) {
        return;
    }

    pages.forEach(page => {
        page.classList.remove("active");
    });

    navigationLinks.forEach(link => {

        const isActive =
            link.dataset.page === pageId;

        link.classList.toggle("active", isActive);

        if (isActive) {
            link.setAttribute("aria-current", "page");
        } else {
            link.removeAttribute("aria-current");
        }

    });

    selectedPage.classList.add("active");

    pageTitle.textContent =
        titles[pageId] || "SkillBridge AI";

    window.scrollTo({
        top: 0,
        behavior: "instant"
    });

}


// SIDEBAR BUTTONS

navigationLinks.forEach(link => {

    link.addEventListener("click", () => {

        showPage(link.dataset.page);

    });

});


// DASHBOARD ACTION BUTTONS

document.querySelectorAll("[data-go]")
    .forEach(button => {

        button.addEventListener("click", () => {

            showPage(button.dataset.go);

        });

    });


// INITIAL PAGE

showPage(workspace.dataset.initialPage || "analyzer");


// SKILL COVERAGE PROGRESS BAR

document.querySelectorAll("[data-progress]")
    .forEach(bar => {

        const value = Number(bar.dataset.progress);

        if (Number.isFinite(value)) {

            const percentage =
                Math.max(0, Math.min(100, value));

            bar.style.width = percentage + "%";

        }

    });


// DISPLAY SELECTED RESUME FILE

const resumeInput =
    document.getElementById("resume");

const fileName =
    document.getElementById("file-name");


resumeInput?.addEventListener("change", () => {

    if (resumeInput.files.length > 0) {

        const file = resumeInput.files[0];

        if (file.size > 5 * 1024 * 1024) {

            resumeInput.setCustomValidity(
                "Please select a PDF smaller than 5 MB."
            );

            resumeInput.reportValidity();

            fileName.textContent =
                "File is too large.";

        } else {

            resumeInput.setCustomValidity("");

            fileName.textContent =
                "Selected: " + file.name;

        }

    } else {

        resumeInput.setCustomValidity("");

        fileName.textContent =
            "PDF format - Maximum 5 MB";

    }

});


// ANALYSIS LOADING SCREEN

const analysisForm =
    document.getElementById("analysis-form");

const loadingOverlay =
    document.getElementById("loading-overlay");

const analyzeButton =
    document.getElementById("analyze-button");


analysisForm?.addEventListener("submit", () => {

    loadingOverlay.hidden = false;

    analyzeButton.disabled = true;

    analyzeButton.textContent = "Analyzing...";

});


// RESET LOADING STATE WHEN RETURNING TO PAGE

window.addEventListener("pageshow", () => {

    if (!loadingOverlay || !analyzeButton) return;
    loadingOverlay.hidden = true;

    analyzeButton.disabled = false;

    analyzeButton.textContent = "Analyze Resume";

});

// INTERVIEW PREPARATION

const skillFilter =
    document.getElementById("skill-filter");

const difficultyFilter =
    document.getElementById("difficulty-filter");

const interviewCards =
    document.querySelectorAll(".interview-card");

const practiceCheckboxes =
    document.querySelectorAll(".practice-checkbox");

const practiceCount =
    document.getElementById("practice-count");

const practicePercentage =
    document.getElementById("practice-percentage");

const practiceProgress =
    document.getElementById("practice-progress");

const noQuestions =
    document.getElementById("no-questions");


// FILTER INTERVIEW QUESTIONS

function filterQuestions() {

    const selectedSkill = skillFilter.value;

    const selectedDifficulty = difficultyFilter.value;

    let visibleCount = 0;

    interviewCards.forEach(card => {

        const skillMatches =
            selectedSkill === "all" ||
            card.dataset.skill === selectedSkill;

        const difficultyMatches =
            selectedDifficulty === "all" ||
            card.dataset.difficulty === selectedDifficulty;

        const visible =
            skillMatches && difficultyMatches;

        card.hidden = !visible;

        if (visible) {
            visibleCount++;
        }

    });

    noQuestions.hidden = visibleCount !== 0;

}


if (skillFilter && difficultyFilter) {

    skillFilter.addEventListener(
        "change",
        filterQuestions
    );

    difficultyFilter.addEventListener(
        "change",
        filterQuestions
    );

}


// UPDATE PREPARATION PROGRESS

function updatePracticeProgress() {

    const total = practiceCheckboxes.length;

    let completed = 0;

    practiceCheckboxes.forEach(checkbox => {

        const card =
            checkbox.closest(".interview-card");

        if (checkbox.checked) {

            completed++;

            card.classList.add("practiced");

        } else {

            card.classList.remove("practiced");

        }

    });

    const percentage = total > 0
        ? Math.round(completed / total * 100)
        : 0;

    if (practiceCount) {

        practiceCount.textContent =
            completed + " of " + total + " practiced";

    }

    if (practicePercentage) {

        practicePercentage.textContent =
            percentage + "%";

    }

    if (practiceProgress) {

        practiceProgress.style.width =
            percentage + "%";

    }

}


// Persist interview progress with CSRF protection.
const interviewSection = document.getElementById("interview");
const saveStatus = document.getElementById("save-status");
const csrfToken = document.querySelector('meta[name="csrf-token"]')?.content;
let pendingSaves = 0;
let saveFailed = false;

practiceCheckboxes.forEach(checkbox => {
    let savedValue = checkbox.checked;
    checkbox.addEventListener("change", async () => {
        if (document.body.dataset.guestMode === "true") {
            updatePracticeProgress();
            return;
        }
        const desiredValue = checkbox.checked;
        checkbox.disabled = true;
        if (pendingSaves === 0) saveFailed = false;
        pendingSaves++;
        if (saveStatus) saveStatus.textContent = "Saving progress...";
        updatePracticeProgress();
        try {
            const analysisId = Number(interviewSection.dataset.analysisId);
            if (!csrfToken || !Number.isInteger(analysisId) || analysisId <= 0) {
                throw new Error("Missing analysis or security token");
            }
            const response = await fetch(interviewSection.dataset.saveUrl, {
                method: "POST",
                credentials: "same-origin",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrfToken
                },
                body: JSON.stringify({
                    analysis_id: analysisId,
                    question_id: checkbox.dataset.questionId,
                    practiced: desiredValue
                })
            });
            if (!response.ok || response.redirected) throw new Error("Save failed");
            const data = await response.json();
            if (!data.success) throw new Error("Save failed");
            savedValue = desiredValue;
        } catch (error) {
            checkbox.checked = savedValue;
            saveFailed = true;
        } finally {
            checkbox.disabled = false;
            pendingSaves--;
            updatePracticeProgress();
            if (saveStatus) saveStatus.textContent = pendingSaves > 0
                ? "Saving progress..."
                : saveFailed ? "Could not confirm all changes. Refresh and try again." : "Progress saved.";
        }
    });
});

updatePracticeProgress();

// ANALYSIS HISTORY CHART

document.querySelectorAll("[data-height]")
    .forEach(bar => {

        const value = Number(bar.dataset.height);

        if (Number.isFinite(value)) {

            const percentage = Math.max(
                0,
                Math.min(100, value)
            );

            bar.style.height = percentage + "%";

        }

    });


// CONFIRM BEFORE DELETING HISTORY

document.querySelectorAll(".delete-form")
    .forEach(form => {

        form.addEventListener("submit", event => {

            const confirmed = window.confirm(

                "Are you sure you want to delete this analysis?"

            );

            if (!confirmed) {

                event.preventDefault();

            }

        });

    });
