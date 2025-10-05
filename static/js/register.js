function validateForm() {
  const fields = ['username', 'email', 'password'];
  const values = {};

  
  fields.forEach(id => {
    values[id] = document.getElementById(id).value.trim();
  });

  const usernameRegex = /^[a-zA-Z0-9!@#$%^&*()_+]{7,}$/;
  const gmailRegex = /^[a-zA-Z0-9._%+-]+@gmail\.com$/;
  const passwordRegex = /^[A-Z][a-zA-Z0-9!@#$%^&*()_+]{7,}$/;
  const specialCharRegex = /[!@#$%^&*()_+]/;
  const numberRegex = /[0-9]/;

  
  if (!values.username) {
    alert("Enter the Username");
    clearAndFocus('username');
    return false;
  }
  if (!values.password) {
    alert("Enter the Password");
    clearAndFocus('password');
    return false;
  }
  if (!values.email) {
    alert("Enter the Email");
    clearAndFocus('email');
    return false;
  }



  if (!usernameRegex.test(values.username)) {
    alert("Username must be at least 7 characters long.");
    clearAndFocus('username');
    return false;
  }

  if (
    !passwordRegex.test(values.password) ||
    !specialCharRegex.test(values.password) ||
    !numberRegex.test(values.password)
  ) {
    alert("Password must start with an uppercase letter, contain a special character and a number.");
    clearAndFocus('password');
    return false;
  }

  if (!gmailRegex.test(values.email)) {
    alert("Email must be a valid Gmail address.");
    clearAndFocus('email');
    return false;
  }

  return true;

 
  function clearAndFocus(fieldId) {
    document.getElementById(fieldId).value = '';
    document.getElementById(fieldId).focus();
  }
}
