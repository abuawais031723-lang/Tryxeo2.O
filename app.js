// Dropdown Toggle Control for "MY STUFF"
function toggleMyStuff() {
    const content = document.getElementById('myStuffContent');
    const arrow = document.getElementById('stuffArrow');
    
    content.classList.toggle('collapsed');
    
    if (content.classList.contains('collapsed')) {
        arrow.innerText = '▼';
    } else {
        arrow.innerText = '▲';
    }
}

// Reset view back to initial Industry Onboarding State
function resetToOnboarding() {
    document.getElementById('consoleScreen').classList.add('hidden');
    document.getElementById('onboardingScreen').classList.remove('hidden');
    document.getElementById('industryInput').value = '';
}

// Main Core Operational Trigger
async function startAsymmetricPipeline() {
    const industryInput = document.getElementById('industryInput');
    const onboardingScreen = document.getElementById('onboardingScreen');
    const consoleScreen = document.getElementById('consoleScreen');
    const activeNicheTitle = document.getElementById('activeNicheTitle');
    const consoleScroller = document.getElementById('consoleScroller');

    const rawNicheValue = industryInput.value.trim();
    if (!rawNicheValue) return;

    // 1. Shift UI state from Input Card to Live Console View
    onboardingScreen.classList.add('hidden');
    consoleScreen.classList.remove('hidden');
    activeNicheTitle.innerText = rawNicheValue;
    
    // 2. Initialize console logs
    consoleScroller.innerHTML = `
        <div class="console-line" style="color: #60a5fa;">[SYSTEM INITIATION] Routing connection via Gojra Station...</div>
        <div class="console-line" style="color: #fbbf24;">[CRAWLER RUNTIME] Deploying global live search hooks to internet index...</div>
        <div class="console-line" style="color: #34d399;">[PROCESSING] Analyzing high-intent transactional data patterns for 2026...</div>
    `;

    try {
        // 3. Fire Post request to Backend serverless route
        const response = await fetch('/api/scan', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ niche: rawNicheValue })
        });

        const data = await response.json();

        if (data.success) {
            // Convert markdown lines or line breaks to visual rows safely
            let cleanPayload = data.payload.replace(/\n/g, '<br>');
            consoleScroller.innerHTML += `
                <div class="console-line" style="color: #4ade80; margin-top: 10px;"><strong>[SCAN COMPLETE] Engine extracted the following hidden assets:</strong></div>
                <div style="padding: 12px; background: rgba(255,255,255,0.01); border-radius: 6px; line-height: 1.8; color: #e2e8f0;">
                    ${cleanPayload}
                </div>
            `;
        } else {
            consoleScroller.innerHTML += `<div class="console-line" style="color: #f87171;">[CORE ENGINE ERROR] ${data.error}</div>`;
        }
    } catch (error) {
        consoleScroller.innerHTML += `<div class="console-line" style="color: #f87171;">[NETWORK EXCEPTION] Secure bridge handshake timed out. Check environment variable parameters.</div>`;
    }
    
    consoleScroller.scrollTop = consoleScroller.scrollHeight;
}