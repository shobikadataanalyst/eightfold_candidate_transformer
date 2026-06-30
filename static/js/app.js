const uploadForm = document.getElementById("uploadForm");
const progressSection = document.getElementById("progressSection");
const progressList = document.getElementById("progressList");

const candidateSection = document.getElementById("candidateSection");

const personalCard = document.getElementById("personalCard");
const skillsCard = document.getElementById("skillsCard");
const educationCard = document.getElementById("educationCard");
const experienceCard = document.getElementById("experienceCard");
const validationCard = document.getElementById("validationCard");
const confidenceCard = document.getElementById("confidenceCard");
const provenanceCard = document.getElementById("provenanceCard");

const downloadButton = document.getElementById("downloadButton");

// @ts-ignore
let latestResult = null;


/* ================================
    Upload Form
================================ */

// @ts-ignore
uploadForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    // @ts-ignore
    progressSection.classList.remove("d-none");

    // @ts-ignore
    candidateSection.classList.add("d-none");

    showProgress();

    // @ts-ignore
    const formData = new FormData(uploadForm);

    try {

        const response = await fetch("/transform", {

            method: "POST",

            body: formData

        });

        const result = await response.json();

        latestResult = result;

        renderDashboard(result);

    }

    catch (error) {

        alert("Transformation failed.");

        console.error(error);

    }

});


/* ================================
        Progress
================================ */

function showProgress() {

    // @ts-ignore
    progressList.innerHTML = "";

    const steps = [

        "CSV Parsed",

        "Resume Parsed",

        "GitHub Parsed",

        "Merge Complete",

        "Validation Complete"

    ];

    steps.forEach(step => {

        // @ts-ignore
        progressList.innerHTML +=

            `<li>✔ ${step}</li>`;

    });

}


/* ================================
        Dashboard
================================ */

// @ts-ignore
function renderDashboard(result) {

    // @ts-ignore
    candidateSection.classList.remove("d-none");

    renderPersonal(result);

    renderSkills(result);

    renderEducation(result);

    renderExperience(result);

    renderValidation(result);

    renderConfidence(result);

    renderProvenance(result);

}


/* ================================
    Personal Information
================================ */

// @ts-ignore
function renderPersonal(result) {

    const c = result.candidate;

    // @ts-ignore
    personalCard.innerHTML = `

<div class="card-header bg-primary text-white">

<h4>👤 Personal Information</h4>

</div>

<div class="card-body">

<div class="info-row">

<span class="info-label">Name</span>

<span class="info-value">${c.full_name ?? "-"}</span>

</div>

<div class="info-row">

<span class="info-label">Email</span>

<span class="info-value">${(c.emails || []).join(", ")}</span>

</div>

<div class="info-row">

<span class="info-label">Phone</span>

<span class="info-value">${(c.phones || []).join(", ")}</span>

</div>

<div class="info-row">

<span class="info-label">Headline</span>

<span class="info-value">${c.headline ?? "-"}</span>

</div>

<div class="info-row">

<span class="info-label">Location</span>

<span class="info-value">${c.location ?? "-"}</span>

</div>

</div>

`;

}


/* ================================
        Skills
================================ */

// @ts-ignore
function renderSkills(result) {

    const skills = result.candidate.skills || [];

    let html = `

<div class="card-header bg-primary text-white">

<h4>💻 Skills</h4>

</div>

<div class="card-body">

`;

    // @ts-ignore
    skills.forEach(skill => {

        html += `<span class="skill-badge">${skill}</span>`;

    });

    html += "</div>";

    // @ts-ignore
    skillsCard.innerHTML = html;

}


/* ================================
        Education
================================ */

// @ts-ignore
function renderEducation(result) {

    const education = result.candidate.education || [];

    // @ts-ignore
    educationCard.innerHTML = `

<div class="card-header bg-primary text-white">

<h4>🎓 Education</h4>

</div>

<div class="card-body">

${education.join("<br>")}

</div>

`;

}


/* ================================
        Experience
================================ */

// @ts-ignore
function renderExperience(result) {

    const experience = result.candidate.experience || [];

    // @ts-ignore
    experienceCard.innerHTML = `

<div class="card-header bg-primary text-white">

<h4>💼 Experience</h4>

</div>

<div class="card-body">

${experience.join("<br>")}

</div>

`;

}


/* ================================
        Validation
================================ */

// @ts-ignore
function renderValidation(result) {

    const valid = result.validation.valid;

    // @ts-ignore
    validationCard.innerHTML = `

<div class="card-header bg-primary text-white">

<h4>✔ Validation</h4>

</div>

<div class="card-body">

<span class="${valid ? "validation-pass" : "validation-fail"}">

${valid ? "Validation Passed" : "Validation Failed"}

</span>

</div>

`;

}


/* ================================
        Confidence
================================ */

// @ts-ignore
function renderConfidence(result) {

    if (result.candidate.confidence === undefined) {

        // @ts-ignore
        confidenceCard.style.display = "none";

        return;

    }

    const value = result.candidate.confidence;

    // @ts-ignore
    confidenceCard.innerHTML = `

<div class="card-header bg-primary text-white">

<h4>📊 Confidence</h4>

</div>

<div class="card-body">

<div class="progress">

<div class="progress-bar bg-success"

style="width:${value}%">

${value}%

</div>

</div>

</div>

`;

}


/* ================================
        Provenance
================================ */

// @ts-ignore
function renderProvenance(result) {

    if (result.candidate.provenance === undefined) {

        // @ts-ignore
        provenanceCard.style.display = "none";

        return;

    }

    // @ts-ignore
    provenanceCard.innerHTML = `

<div class="card-header bg-primary text-white">

<h4>📍 Provenance</h4>

</div>

<div class="card-body">

${result.candidate.provenance}

</div>

`;

}


/* ================================
        Download
================================ */

// @ts-ignore
downloadButton.addEventListener("click", function () {

    // @ts-ignore
    if (!latestResult)

        return;

    const blob = new Blob(

        [

            JSON.stringify(

                latestResult,

                null,

                4

            )

        ],

        {

            type: "application/json"

        }

    );

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");

    link.href = url;

    link.download = "candidate_output.json";

    link.click();

});