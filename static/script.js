
const searchInput = document.getElementById("searchInput");
const categoryCards = document.querySelectorAll(".category-card");
const results = document.getElementById("results");

// Load helplines from the backend
async function loadHelplines(search = "", category = "") {
    results.innerHTML = "<p>Loading helpline information...</p>";

    try {
        const params = new URLSearchParams();

        if (search) {
            params.append("search", search);
        }

        if (category) {
            params.append("category", category);
        }

        const response = await fetch(`/api/helplines?${params}`);

        if (!response.ok) {
            throw new Error("Unable to load helpline information.");
        }

        const data = await response.json();

        results.innerHTML = "";

        if (data.length === 0) {
            results.textContent = "No matching helplines found.";
            return;
        }

        data.forEach(item => {
            const card = document.createElement("div");
            card.className = "result-card";

            const name = document.createElement("h3");
            name.textContent = item.name;

            const description = document.createElement("p");
            description.textContent = item.description;

            const categoryText = document.createElement("p");
            categoryText.textContent = "Category: " + item.category;

            const phone = document.createElement("p");
            phone.textContent = "Phone: " + item.phone_number;

            const callLink = document.createElement("a");
            callLink.href = "tel:" + item.phone_number;
            callLink.textContent = "Call Now";
            callLink.className = "call-button";

            card.append(name, description, categoryText, phone, callLink);
            results.appendChild(card);
        });

    } catch (error) {
        results.textContent =
            "Unable to load information. Please try again later.";
    }
}

// Search as the user types
searchInput.addEventListener("input", function () {
    loadHelplines(searchInput.value.trim());
});

// Category selection
categoryCards.forEach(card => {
    card.addEventListener("click", function () {
        const selectedCategory = card.dataset.category;
        loadHelplines("", selectedCategory);
    });
});
