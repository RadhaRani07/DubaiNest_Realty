document.addEventListener("DOMContentLoaded", function () {

    // PROPERTY SEARCH
    const searchButton = document.getElementById("searchProperties");

    if (searchButton) {
        searchButton.addEventListener("click", function () {

            const location = document.getElementById("locationFilter")?.value.toLowerCase() || "";
            const type = document.getElementById("typeFilter")?.value.toLowerCase() || "";
            const budget = Number(document.getElementById("budgetFilter")?.value || 0);

            const cards = document.querySelectorAll(".property-card");
            let count = 0;

            cards.forEach(function (card) {

                const locationElement = card.querySelector(".property-info p");
                const typeElement = card.querySelector(".property-type");
                const priceElement = card.querySelector(".property-info h4");

                const propertyLocation = locationElement?.textContent.toLowerCase() || "";
                const propertyType = typeElement?.textContent.toLowerCase() || "";
                const propertyPrice = Number(
                    priceElement?.textContent.replace(/[^0-9]/g, "") || 0
                );

                const locationMatch = !location || propertyLocation.includes(location);
                const typeMatch = !type || propertyType.includes(type);
                const budgetMatch = !budget || propertyPrice <= budget;

                if (locationMatch && typeMatch && budgetMatch) {
                    card.style.display = "";
                    count++;
                } else {
                    card.style.display = "none";
                }
            });

            let message = document.getElementById("searchMessage");

            if (!message) {
                message = document.createElement("p");
                message.id = "searchMessage";

                const propertyGrid = document.querySelector("#properties .property-grid");

                if (propertyGrid) {
                    propertyGrid.before(message);
                }
            }

            if (message) {
                message.textContent = count + " properties found";
            }

            document.querySelector("#properties")?.scrollIntoView({
                behavior: "smooth"
            });
        });
    }


    // CUSTOMER ENQUIRY FORM
    const enquiryForm = document.getElementById("enquiryForm");

    if (enquiryForm) {
        enquiryForm.addEventListener("submit", async function (event) {

            event.preventDefault();

            const submitButton = enquiryForm.querySelector("button");
            const formMessage = document.getElementById("formMessage");

            const customerData = {
                name: document.getElementById("customerName").value.trim(),
                email: document.getElementById("customerEmail").value.trim(),
                phone: document.getElementById("customerPhone").value.trim(),
                message: document.getElementById("customerMessage").value.trim()
            };

            submitButton.disabled = true;
            submitButton.textContent = "Submitting...";

            try {

                const response = await fetch("/submit-enquiry", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(customerData)
                });

                const result = await response.json();

                formMessage.textContent = result.message;

                if (response.ok && result.success) {
                    formMessage.style.color = "green";
                    enquiryForm.reset();
                } else {
                    formMessage.style.color = "red";
                }

            } catch (error) {

                formMessage.textContent = "Something went wrong. Please try again.";
                formMessage.style.color = "red";

            } finally {

                submitButton.disabled = false;
                submitButton.textContent = "Submit Enquiry";

            }

        });
    }

    console.log("DubaiNest Realty loaded successfully!");

});