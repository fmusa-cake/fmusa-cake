document.addEventListener("DOMContentLoaded", function () {
    // Handles grid items click event to open modal
    document.querySelectorAll(".grid-item").forEach(item => {
        item.addEventListener("click", function() {
            openModal(this);
        });
    });

    // Event delegation for delete buttons inside the modal
    document.body.addEventListener("click", function (event) {
        if (event.target.classList.contains("btn") && event.target.classList.contains("delete")) {
            event.stopPropagation(); // Prevents modal from closing or propagating
            let gridItem = document.querySelector(`.grid-item[data-patient-id="${event.target.dataset.patientId}"]`);
            if (gridItem) {
                let confirmDelete = confirm("Are you sure you want to delete this patient?");
                if (confirmDelete) {
                    gridItem.remove(); // Removes the grid item from the DOM
                    closeModal();
                }
            }
        }
    });

    // View Button in modal
    let viewButton = document.querySelector(".btn.view");
    if (viewButton) {
        viewButton.addEventListener("click", function () {
            let url = this.getAttribute("data-url");
            if (url) window.location.href = url;
    });
}

    });

    // Update Button in modal
    let UpdateButton = document.querySelector(".btn.update");
    if (UpdateButton) {
        UpdateButton.addEventListener("click", function() {
            let url = this.getAttribute("data-url");
            if (url) window.location.href = url;
    
    });
}

    // Return to Dashboard Button
    let dashboardButton = document.querySelector(".btn.dashboard");
    if (dashboardButton) {
        dashboardButton.addEventListener("click", function () {
            window.location.href = "dashboard.html";
        });
    }

    // Logout Button
    let logoutButton = document.querySelector(".btn.logout");
    if (logoutButton) {
        logoutButton.addEventListener("click", function () {
            window.location.href = "index.html";
        });
    }

    // Tab Button functionality
    const tabButtons = document.querySelectorAll(".tab-button");
    const tabContents = document.querySelectorAll(".tab-content");

    tabButtons.forEach((button) => {
        button.addEventListener("click", function () {
            const tabId = this.getAttribute("data-tab");

            // Hide all tab contents and remove active class from buttons
            tabContents.forEach((content) => content.classList.remove("active"));
            tabButtons.forEach((btn) => btn.classList.remove("active"));

            // Show the selected tab content and highlight the active button
            const selectedTab = document.getElementById(tabId);
            if (selectedTab) {
                selectedTab.classList.add("active");
            }
            this.classList.add("active");
        });
    });

    // Ensure the first tab is shown by default
    if (tabButtons.length > 0 && tabContents.length > 0) {
        tabButtons[0].classList.add("active");
        tabContents[0].classList.add("active");
    }

    function openModal(gridItem) {
        console.log("Modal Triggered for:", gridItem); // Debugging check
    
        const patientName = gridItem.getAttribute("data-patient-name");
        const patientId = gridItem.getAttribute("data-patient-id");
        const viewUrl = gridItem.getAttribute("data-view-url");
        const editUrl = gridItem.getAttribute("data-edit-url");
    
        console.log("Patient Name:", patientName);
        console.log("Patient ID:", patientId);
    
        // Set patient name in the modal
        let modalTitle = document.getElementById("modal-patient-name");
        if (modalTitle) {
            modalTitle.textContent = `Options for ${patientName}`;
        }
    
        // Set URLs and patient id to buttons
        let viewBtn = document.querySelector(".btn.view");
        let editBtn = document.querySelector(".btn.update");
        let deleteBtn = document.querySelector(".btn.delete");
    
        if (viewBtn) {
            viewBtn.setAttribute("data-url", viewUrl);
            viewBtn.onclick = function () {
                window.location.href = viewUrl;
            };
        }
    
        if (editBtn) {
            editBtn.setAttribute("data-url", editUrl);
            editBtn.onclick = function () {
                window.location.href = editUrl;
            };
        }
    
        if (deleteBtn) {
            deleteBtn.setAttribute("data-patient-id", patientId);
            deleteBtn.onclick = function () {
                confirmDelete(patientId);
            };
        }
    
        // Show modal
        let modal = document.getElementById("popup-modal");
        if (modal) {
            modal.style.display = "block";
            console.log("Modal Opened Successfully!");  // Debugging
        } else {
            console.error("Modal not found in DOM!");
        }
    }
    
    // Function to confirm delete action
    function confirmDelete(patientId) {
        let confirmDelete = confirm("Are you sure you want to delete this patient?");
        if (confirmDelete) {
            console.log(`Deleting patient with ID: ${patientId}`);
            // Here, you could add an AJAX request to delete from the database
        }
    }
    
    // Close modal function
    function closeModal() {
        document.getElementById("popup-modal").style.display = "none";
    }
    
    // Close modal when clicking outside of it
    window.onclick = function (event) {
        let modal = document.getElementById("popup-modal");
        if (event.target === modal) {
            closeModal();
        }
    };
    
