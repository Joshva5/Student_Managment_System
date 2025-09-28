
function validateMarks() {
    let isValid = true;
    let fields = ['tamil', 'english', 'maths', 'science', 'social'];
    let invalidFields = [];
    let firstInvalidField = null;

    fields.forEach(function(field) {
        let value = parseFloat(document.getElementById(field).value);
        if (!isValidRange(value)) {
            invalidFields.push(field.toUpperCase());
            if (!firstInvalidField) {
                firstInvalidField = field;
            }
            isValid = false;
        }
    });

    if (!isValid) {
        alert("The following marks must be between 0 and 100: " + invalidFields.join(", "));
        if (firstInvalidField) {
            document.getElementById(firstInvalidField).focus();
            document.getElementById(firstInvalidField).value = '';
        }
    }

    return isValid;
}

function isValidRange(value) {
    return !isNaN(value) && value >= 0 && value <= 100;
}







/*

<script>
function validateMarks() {
    let isValid = true;
    let fields = ['tamil', 'english', 'maths', 'science', 'social'];
    let invalidFields = [];
    let firstInvalidField = null;

    fields.forEach(function(field) {
        let value = parseFloat(document.getElementById(field).value);
        if (!isValidRange(value)) {
            invalidFields.push(field.toUpperCase());
            if (!firstInvalidField) {
                firstInvalidField = field;
            }
            isValid = false;
        }
    });

    if (!isValid) {
        alert("The following marks must be between 0 and 100: " + invalidFields.join(", "));
        if (firstInvalidField) {
            document.getElementById(firstInvalidField).focus();
            document.getElementById(firstInvalidField).value = '';
        }
    }

    return isValid;
}

function isValidRange(value) {
    return !isNaN(value) && value >= 0 && value <= 100;
}


*/
