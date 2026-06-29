// --- INTERACTIVE PYTHON ROADMAP ENGINE ---


if (window.innerWidth < 600) {
    chrome.tabs.create({ url: chrome.runtime.getURL("dashboard.html") });
    window.close();
}
const API_BASE = "http://10.103.27.24:8000/api/v1/challenges";

async function initializeApp() {
    try {
        // 1. Fetch the complete curriculum from our API
        const res = await fetch(`${API_BASE}/all`);
        if (!res.ok) throw new Error("Server disconnected");
        const curriculum = await res.json();
        
        const listContainer = document.getElementById("syllabus-list");
        listContainer.innerHTML = ""; // Clear loader text

        // 2. Loop through the API response keys and render items into sidebar
        Object.keys(curriculum).forEach((key, index) => {
            const item = curriculum[key];
            const div = document.createElement("div");
            div.className = `syllabus-item ${index === 0 ? 'active' : ''}`;
            div.innerHTML = `
                <div>${item.level}</div>
                <p>Day ${item.day}: ${item.title}</p>
            `;
            
            // Onclick handler updates content cards asynchronously
            div.onclick = () => {
                document.querySelectorAll('.syllabus-item').forEach(el => el.classList.remove('active'));
                div.classList.add('active');
                renderActiveChallenge(item);
            };

            listContainer.appendChild(div);
        });

        // Preload the very first item as active
        if (Object.keys(curriculum).length > 0) {
            renderActiveChallenge(curriculum[1]);
        }

    } catch (err) {
        console.error(err);
        document.getElementById("day-title").innerText = "Python Server Offline";
        document.getElementById("concept-text").innerText = "Please start your API by running:python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload ";
    }
}

function renderActiveChallenge(data) {
    document.getElementById('dev-level').innerText = data.level;
    document.getElementById('day-title').innerText = `Day ${data.day}: ${data.title}`;
    document.getElementById('concept-text').innerText = data.concept;
    document.getElementById('challenge-text').innerText = data.challenge;
    document.getElementById('code-snippet').innerText = data.code;
}

// Boot the execution layout
initializeApp();