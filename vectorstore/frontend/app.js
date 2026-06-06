const chatBox = document.getElementById(
    "content-area"
);

/* TYPEWRITER EFFECT */

async function typeWriter(element,text){

    element.innerHTML = "";

    const temp =
        document.createElement("div");

    temp.innerHTML = text;

    const plainText =
        temp.innerText;

    let i = 0;

    while(i < plainText.length){

        element.innerHTML =
            marked.parse(
                plainText.substring(0,i)
            );

        i++;

        await new Promise(
            resolve => setTimeout(resolve,8)
        );
    }
}

/* THINKING ANIMATION */

function createThinkingAnimation(){

    return `

    <div class="thinking-container">

        <div class="thinking-dots">

            <span></span>
            <span></span>
            <span></span>

        </div>

        <p>
            Analyzing Oncology Knowledge...
        </p>

    </div>
    `;
}

/* SEND MESSAGE */

async function sendMessage(){

    const questionInput =
        document.getElementById(
            "question"
        );

    const question =
        questionInput.value.trim();

    if(question === ""){
        return;
    }

    /* USER MESSAGE */

    const userDiv =
        document.createElement("div");

    userDiv.className =
        "user-message";

    userDiv.innerHTML =
        marked.parse(question);

    chatBox.appendChild(userDiv);

    questionInput.value = "";

    /* THINKING MESSAGE */

    const botDiv =
        document.createElement("div");

    botDiv.className =
        "bot-message";

    botDiv.innerHTML =
        createThinkingAnimation();

    chatBox.appendChild(botDiv);

    chatBox.scrollTop =
        chatBox.scrollHeight;

    try{

        const response =
            await fetch(
                "http://127.0.0.1:8000/chat",
                {
                    method:"POST",

                    headers:{
                        "Content-Type":
                        "application/json"
                    },

                    body:JSON.stringify({
                        question:question
                    })
                }
            );

        const data =
            await response.json();

        /* FORMAT RESPONSE */

        const formatted =
            marked.parse(
                data.answer
            );

        /* STREAM RESPONSE */

        await typeWriter(
            botDiv,
            formatted
        );

    }
    catch(error){

        botDiv.innerHTML =
        `
        <p>
            Error connecting to backend.
        </p>
        `;
    }

    chatBox.scrollTop =
        chatBox.scrollHeight;
}

/* OPEN PANELS */

function openTab(tabId){

    const contentArea =
        document.getElementById(
            "content-area"
        );

    const pageTitle =
        document.getElementById(
            "page-title"
        );

    let html = "";

    /* SYMPTOMS */

    if(tabId === "symptoms"){

        pageTitle.innerText =
            "Symptoms Checker";

        html = `

        <div class="info-grid">

            <div class="info-card"
                 onclick="askQuestion('What are symptoms of lung cancer?')">

                 Persistent Cough

            </div>

            <div class="info-card"
                 onclick="askQuestion('What causes unexplained weight loss in cancer patients?')">

                 Unexplained Weight Loss

            </div>

            <div class="info-card"
                 onclick="askQuestion('Cancer related fatigue symptoms')">

                 Fatigue

            </div>

            <div class="info-card"
                 onclick="askQuestion('Blood in stool causes and cancer relation')">

                 Blood in Stool

            </div>

            <div class="info-card"
                 onclick="askQuestion('What does a breast lump indicate?')">

                 Breast Lump

            </div>

            <div class="info-card"
                 onclick="askQuestion('Chronic pain and cancer diagnosis')">

                 Chronic Pain

            </div>

        </div>
        `;
    }

    /* CANCER TYPES */

    else if(tabId === "cancers"){

        pageTitle.innerText =
            "Cancer Types";

        html = `

        <div class="info-grid">

            <div class="info-card"
                 onclick="askQuestion('Explain lung cancer in detail')">

                 Lung Cancer

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain breast cancer in detail')">

                 Breast Cancer

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain skin cancer in detail')">

                 Skin Cancer

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain liver cancer in detail')">

                 Liver Cancer

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain leukemia in detail')">

                 Leukemia

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain lymphoma in detail')">

                 Lymphoma

            </div>

        </div>
        `;
    }

    /* TREATMENTS */

    else if(tabId === "treatments"){

        pageTitle.innerText =
            "Treatments";

        html = `

        <div class="info-grid">

            <div class="info-card"
                 onclick="askQuestion('Explain chemotherapy treatment')">

                 Chemotherapy

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain immunotherapy treatment')">

                 Immunotherapy

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain radiation therapy')">

                 Radiation Therapy

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain surgical oncology')">

                 Surgery

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain targeted therapy')">

                 Targeted Therapy

            </div>

            <div class="info-card"
                 onclick="askQuestion('Explain CAR-T therapy')">

                 CAR-T Therapy

            </div>

        </div>
        `;
    }

    /* RESEARCH */

    else if(tabId === "research"){

        pageTitle.innerText =
            "Latest Research";

        html = `

        <div class="info-grid">

            <div class="info-card"
                 onclick="askQuestion('Latest AI research in oncology')">

                 AI Pathology

            </div>

            <div class="info-card"
                 onclick="askQuestion('Latest precision oncology research')">

                 Precision Oncology

            </div>

            <div class="info-card"
                 onclick="askQuestion('Latest genomic medicine research')">

                 Genomic Medicine

            </div>

            <div class="info-card"
                 onclick="askQuestion('Latest CAR-T innovations')">

                 CAR-T Innovations

            </div>

        </div>
        `;
    }

    /* AI FEATURES */

    else if(tabId === "features"){

        pageTitle.innerText =
            "AI Features";

        html = `

        <div class="info-grid">

            <div class="info-card">

                 Adaptive RAG

            </div>

            <div class="info-card">

                 Corrective RAG

            </div>

            <div class="info-card">

                 LangGraph Agents

            </div>

            <div class="info-card">

                 Hybrid Retrieval

            </div>

            <div class="info-card">

                 DuckDuckGo Search

            </div>

            <div class="info-card">

                 Persistent Memory

            </div>

        </div>
        `;
    }

    /* EMERGENCY */

    else if(tabId === "emergency"){

        pageTitle.innerText =
            "Emergency Warning";

        html = `

        <div class="warning-panel">

            <h2>
                Seek Immediate Medical Help If You Have:
            </h2>

            <ul>

                <li>Severe Bleeding</li>

                <li>Difficulty Breathing</li>

                <li>Loss of Consciousness</li>

                <li>Severe Chest Pain</li>

                <li>Sudden Neurological Symptoms</li>

            </ul>

        </div>
        `;
    }

    /* DISCLAIMER */

    else if(tabId === "disclaimer"){

        pageTitle.innerText =
            "Medical Disclaimer";

        html = `

        <div class="warning-panel">

            <h2>
                Medical Disclaimer
            </h2>

            <p>

                This AI assistant provides
                informational support only
                and is NOT a replacement
                for licensed medical
                professionals.

            </p>

        </div>
        `;
    }

    contentArea.innerHTML = html;

    /* CLOSE MOBILE SIDEBAR */

    if(window.innerWidth < 850){

        document.getElementById(
            "sidebar"
        ).classList.remove(
            "show-sidebar"
        );
    }
}

/* AUTO ASK QUESTIONS */

function askQuestion(question){

    document.getElementById(
        "question"
    ).value = question;

    sendMessage();
}

/* MOBILE SIDEBAR */

function toggleSidebar(){

    document.getElementById(
        "sidebar"
    ).classList.toggle(
        "show-sidebar"
    );
}

/* SIDEBAR SEARCH */

function searchFromSidebar(){

    const input =
        document.getElementById(
            "sidebar-search-input"
        );

    const query =
        input.value.trim();

    if(query === ""){
        return;
    }

    document.getElementById(
        "question"
    ).value = query;

    sendMessage();

    input.value = "";
}

/* ENTER KEY */

function handleSidebarSearch(event){

    if(event.key === "Enter"){

        searchFromSidebar();
    }
}