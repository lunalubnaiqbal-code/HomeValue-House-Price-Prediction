
document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector(".prediction-box form");

    if (form) {
        form.addEventListener("submit", function (event) {

            const area = Number(form.querySelector('[name="area"]').value);
            const age = Number(form.querySelector('[name="age"]').value);

            if (area <= 0 || age < 0) {
                event.preventDefault();
                alert("Please enter valid property details.");
                return;
            }

            const button = form.querySelector("button");
            button.textContent = "Calculating Your Property Value...";
            button.disabled = true;
        });
    }

});
