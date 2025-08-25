document.addEventListener("DOMContentLoaded", function() {
    const dropdowns = document.querySelectorAll(".dropdown-btn");

    dropdowns.forEach(btn => {
        btn.addEventListener("click", function() {
            const content = this.nextElementSibling;

            // Alternar visibilidade
            if (content.style.display === "block") {
                content.style.display = "none";
            } else {
                content.style.display = "block";
            }

            dropdowns.forEach(b => b.classList.remove('active'));
            this.classList.add('active')
        });
    });
});
