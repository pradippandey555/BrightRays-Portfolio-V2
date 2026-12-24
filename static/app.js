(function () {
    const menuBtn = document.getElementById("menu-btn");
    const navLinks = document.getElementById("nav-links");
    if (menuBtn && navLinks) {
        menuBtn.addEventListener("click", function () {
            const open = navLinks.classList.toggle("open");
            menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
        });
        navLinks.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", function () {
                navLinks.classList.remove("open");
                menuBtn.setAttribute("aria-expanded", "false");
            });
        });
    }

    function bindFilters(buttonSelector, itemSelector) {
        const buttons = document.querySelectorAll(buttonSelector);
        const items = document.querySelectorAll(itemSelector);
        if (!buttons.length || !items.length) return;

        buttons.forEach(function (button) {
            button.addEventListener("click", function () {
                const filter = button.getAttribute("data-filter");
                buttons.forEach(function (btn) { btn.classList.remove("active"); });
                button.classList.add("active");
                items.forEach(function (item) {
                    const tags = (item.getAttribute("data-filters") || "").split(/\s+/);
                    const show = filter === "all" || tags.indexOf(filter) !== -1;
                    item.classList.toggle("hidden", !show);
                });
            });
        });
    }

    bindFilters("[data-skill-filter]", "[data-skill-card]");
    bindFilters("[data-project-filter]", "[data-project-card]");
    bindFilters("[data-subject-filter]", "[data-subject-card]");

    const terminalForm = document.getElementById("terminal-form");
    const terminalInput = document.getElementById("terminal-input");
    const terminalLog = document.getElementById("terminal-log");

    function appendLine(text, kind) {
        if (!terminalLog) return;
        const line = document.createElement("div");
        line.className = "terminal-line " + (kind || "sys");
        line.textContent = text;
        terminalLog.appendChild(line);
        terminalLog.scrollTop = terminalLog.scrollHeight;
    }

    if (terminalForm && terminalInput && terminalLog) {
        terminalForm.addEventListener("submit", async function (event) {
            event.preventDefault();
            const command = terminalInput.value.trim();
            if (!command) return;
            appendLine("$ " + command, "user");
            terminalInput.value = "";
            terminalInput.disabled = true;
            try {
                const response = await fetch("/api/terminal", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ command: command })
                });
                const data = await response.json();
                appendLine(data.response || "No response.", response.ok ? "sys" : "err");
            } catch (error) {
                appendLine("Unable to reach the terminal service. Other site sections still work.", "err");
            } finally {
                terminalInput.disabled = false;
                terminalInput.focus();
            }
        });
    }
})();
