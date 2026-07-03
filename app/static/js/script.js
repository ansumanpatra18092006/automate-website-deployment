/**
 * script.js
 * ---------
 * Frontend JavaScript for the CI/CD demo website.
 *
 * Responsibilities:
 * 1. On the Home page, fetch live data from the Flask REST API
 *    (/api/services) and render it into the page - proving the
 *    frontend and backend are truly connected.
 * 2. On the Contact page, handle the form submission without
 *    reloading the page (since we don't have a real backend
 *    endpoint for messages in this beginner project).
 */

// ---------------------------------------------------------------
// 1. Fetch services from the Flask API (only runs if #services-list exists)
// ---------------------------------------------------------------
document.addEventListener("DOMContentLoaded", () => {
    const servicesList = document.getElementById("services-list");

    if (servicesList) {
        fetch("/api/services")
            .then((response) => {
                if (!response.ok) {
                    throw new Error("Network response was not ok");
                }
                return response.json();
            })
            .then((data) => {
                servicesList.innerHTML = ""; // clear "Loading..." text
                data.services.forEach((service) => {
                    const li = document.createElement("li");
                    li.innerHTML = `<strong>${service.name}</strong> - ${service.description}`;
                    servicesList.appendChild(li);
                });
            })
            .catch((error) => {
                servicesList.innerHTML = "<li>Could not load services (API unreachable).</li>";
                console.error("Error fetching /api/services:", error);
            });
    }

    // ---------------------------------------------------------------
    // 2. Handle contact form submission (client-side only demo)
    // ---------------------------------------------------------------
    const contactForm = document.getElementById("contactForm");
    const formStatus = document.getElementById("formStatus");

    if (contactForm) {
        contactForm.addEventListener("submit", (event) => {
            event.preventDefault(); // stop the page from reloading
            formStatus.textContent = "✅ Thank you! Your message has been received.";
            contactForm.reset();
        });
    }
});
