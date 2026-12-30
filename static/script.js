const input = document.getElementById("identifiers");
const validateBtn = document.getElementById("validateBtn");
const downloadBtn = document.getElementById("downloadBtn");
const clearBtn = document.getElementById("clearBtn");

const resultsBody = document.getElementById("resultsBody");
const summary = document.getElementById("summary");

const totalCount = document.getElementById("totalCount");
const validCount = document.getElementById("validCount");
const invalidCount = document.getElementById("invalidCount");

// Validate identifiers
validateBtn.addEventListener("click", async () => {

    const identifiers = input.value
        .split("\n")
        .map(item => item.trim())
        .filter(item => item !== "");

    if (identifiers.length === 0) {
        alert("Please enter at least one identifier.");
        return;
    }

    try {

        const response = await fetch("/validate/bulk", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ identifiers })
        });

        const data = await response.json();

        resultsBody.replaceChildren();

        data.results.forEach(item => {

    const row = document.createElement("tr");

    const details = item.details || {};

    const values = [
        item.identifier,
        item.type,
        item.status,
        details.listing_status || "-",
        details.state_name || "-",
        details.incorporation_year || "-",
        details.company_type || "-",
        item.message
    ];

    values.forEach(value => {

        const cell = document.createElement("td");
        cell.textContent = value;
        row.appendChild(cell);

    });

    row.children[2].className =
        item.status === "Valid" ? "valid" : "invalid";

    resultsBody.appendChild(row);

});

        summary.textContent =
            `Total: ${data.total} | Valid: ${data.valid_count} | Invalid: ${data.invalid_count}`;
            totalCount.textContent = data.total;
validCount.textContent = data.valid_count;
invalidCount.textContent = data.invalid_count;

    } catch (error) {

        alert("Unable to connect to the validation API.");

    }

});

// Download CSV
downloadBtn.addEventListener("click", async () => {

    const identifiers = input.value
        .split("\n")
        .map(item => item.trim());

    if (identifiers.every(item => item === "")) {
        alert("Please enter at least one identifier.");
        return;
    }

    try {

        const response = await fetch("/validate/bulk/csv", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ identifiers })
        });

        if (!response.ok) {
            throw new Error("CSV download failed");
        }

        const blob = await response.blob();

        const url = window.URL.createObjectURL(blob);

        const link = document.createElement("a");
        link.href = url;
        link.download = "validation_results.csv";

        link.click();

        window.URL.revokeObjectURL(url);

    } catch (error) {

        alert("Unable to download CSV.");

    }

});

// Clear all fields
clearBtn.addEventListener("click", () => {

    input.value = "";
    resultsBody.replaceChildren();
    summary.textContent = "";

    totalCount.textContent = "0";
    validCount.textContent = "0";
    invalidCount.textContent = "0";

});