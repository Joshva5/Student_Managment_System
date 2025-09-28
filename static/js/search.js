document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("form");

    const regSelect = document.getElementById("reg");
    const regInput = document.getElementById("reg_search");

    const marksSelect = document.getElementById("marks");
    const marksConditionSelect = document.getElementById("marks_condition");
    const marksInput = document.getElementById("marks_search");

   
    function validateInputField(input) {
        if (input.value.trim() !== "") {
            input.style.border = "2px solid green";
        } else {
            input.style.border = "2px solid red";
        }
    }

    
    [regInput, marksInput].forEach(input => {
        input.addEventListener("input", () => validateInputField(input));
    });

   
    [regSelect, marksSelect, marksConditionSelect].forEach(select => {
        select.addEventListener("change", function () {
            if (this.value === "") {
                this.style.border = "2px solid red";
            } else {
                this.style.border = "2px solid green";
            }
        });
    });

    
    form.addEventListener("submit", function (e) {
        let valid = true;

        
        if (regSelect.value && !regInput.value) {
            alert("Please enter a Register Number.");
            regInput.focus();
            valid = false;
        }

        
        const anyMarksFieldSelected = marksSelect.value || marksConditionSelect.value || marksInput.value;

        if (anyMarksFieldSelected) {
            if (!marksSelect.value || !marksConditionSelect.value || !marksInput.value) {
                alert("Please complete all fields for Marks filtering (Subject, Condition, and Value).");
                if (!marksSelect.value) marksSelect.focus();
                else if (!marksConditionSelect.value) marksConditionSelect.focus();
                else if (!marksInput.value) marksInput.focus();
                valid = false;
            }
        }

       
        if (!valid) {
            e.preventDefault();
        }
    });
});
