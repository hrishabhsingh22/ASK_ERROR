// DOM Elements
const errorInput = document.getElementById('error-input');
const analyzeBtn = document.getElementById('analyze-btn');
const clearBtn = document.getElementById('clear-btn');
const loadingIndicator = document.getElementById('loading-indicator');
const apiErrorDiv = document.getElementById('api-error');
const apiErrorText = document.getElementById('api-error-text');
const outputSection = document.getElementById('output-section');

// Output Panels
const explanationContent = document.getElementById('explanation-content');
const solutionContent = document.getElementById('solution-content');
const tipsContent = document.getElementById('tips-content');

const fallbackPanel = document.getElementById('fallback-panel');
const fallbackContent = document.getElementById('fallback-content');


// Format AI text into HTML
function formatResponseText(text) {

    if (!text) return "";

    let html = text

        .replace(/```([\s\S]*?)```/g, '<pre><code>$1</code></pre>')

        .replace(/`([^`]+)`/g, '<code>$1</code>')

        .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')

        .replace(/\n/g, '<br>');

    return html;
}


// Parse structured AI response
function parseAndDisplaySections(fullText) {

    let meaning = "";
    let causes = "";
    let solution = "";
    let prevention = "";

    if (fullText.includes("MEANING") || fullText.includes("Meaning")) {

        meaning = fullText.split("MEANING:")[1]
            ?.split("CAUSES:")[0] || "";

        causes = fullText.split(/CAUSES:|Possible Causes:/)[1]
            ?.split("SOLUTION:")[0] || "";

        solution = fullText.split(/SOLUTION:|Fix:/)[1]
            ?.split("PREVENTION:")[0] || "";

        prevention = fullText.split(/PREVENTION:|Tips:/)[1] || "";
    }


    if (!meaning) {

        fallbackPanel.style.display = "flex";

        fallbackContent.innerHTML = formatResponseText(fullText);

        return;
    }


    fallbackPanel.style.display = "none";

    explanationContent.parentElement.style.display = "flex";
    solutionContent.parentElement.style.display = "flex";
    tipsContent.parentElement.style.display = "flex";


    explanationContent.innerHTML = formatResponseText(meaning.trim());

    solutionContent.innerHTML = formatResponseText(solution.trim());

    tipsContent.innerHTML = formatResponseText(prevention.trim());
}



// Analyze button click
analyzeBtn.addEventListener('click', async () => {

    const userInput = errorInput.value.trim();

    if (!userInput) {

        errorInput.style.borderColor = "red";

        setTimeout(() => {

            errorInput.style.borderColor = "";

        }, 1500);

        return;
    }


    apiErrorDiv.classList.add('hidden');

    outputSection.classList.add('hidden');

    loadingIndicator.classList.remove('hidden');

    analyzeBtn.disabled = true;


    explanationContent.innerHTML = "Analyzing...";
    solutionContent.innerHTML = "";
    tipsContent.innerHTML = "";


    try {

        const response = await fetch(

            "http://127.0.0.1:8000/analyze-error",

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    error: userInput

                })

            }

        );


        if (!response.ok) {

            throw new Error("Server error: " + response.status);

        }


        const data = await response.json();


        parseAndDisplaySections(data.analysis);


        outputSection.classList.remove('hidden');

    }

    catch (err) {

        console.error(err);

        apiErrorText.textContent = "Error: " + err.message;

        apiErrorDiv.classList.remove('hidden');

    }

    finally {

        loadingIndicator.classList.add('hidden');

        analyzeBtn.disabled = false;

    }

});



// Clear button
clearBtn.addEventListener('click', () => {

    errorInput.value = "";

    outputSection.classList.add('hidden');

    apiErrorDiv.classList.add('hidden');

});