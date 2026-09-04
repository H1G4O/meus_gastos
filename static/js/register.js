const usernameField = document.querySelector('#usernameField');
const emailField = document.querySelector('#emailField');
const passwordField = document.querySelector('#passwordField');

const usernameFeedbackArea = document.querySelector('.usernameFeedbackArea');
const emailFeedbackArea = document.querySelector('.emailFeedbackArea');
const showPasswordToggle = document.querySelector('.showPasswordToggle');

const handleToggleInput = (e)=>{
    if(showPasswordToggle.textContent === "Show Password"){
        showPasswordToggle.textContent = "Hide Password";

        passwordField.setAttribute("type", "text");

    }else{
        showPasswordToggle.textContent = "Show Password";

        passwordField.setAttribute("type", "password");

    };
};


usernameField.addEventListener("keyup", (e)=>{
    const usernameVal = e.target.value;
    
    usernameField.classList.remove("is-invalid");
    usernameFeedbackArea.style.display = "none";
    if(usernameVal.length > 0){
        fetch("/authentication/validate_username/", {
            body : JSON.stringify({username : usernameVal}), 
            method:"POST",
        })
        .then(res=>res.json())
        .then((data)=>{
            console.log("data", data);

            if(data.username_error){
                usernameField.classList.add("is-invalid");
                usernameFeedbackArea.style.display = "block";
                usernameFeedbackArea.innerHTML = `<p>${data.username_error}</p>`;
            }
        });
    }
});

emailField.addEventListener("keyup", (e)=>{
    const emailVal = e.target.value;
    
    emailField.classList.remove("is-invalid");
    emailFeedbackArea.style.display = "none";
    if(emailVal.length > 0){
        fetch("/authentication/validate_email/", {
            body : JSON.stringify({email : emailVal}), 
            method:"POST",
        })
        .then(res=>res.json())
        .then((data)=>{
            console.log("data", data);

            if(data.email_error){
                emailField.classList.add("is-invalid");
                emailFeedbackArea.style.display = "block";
                emailFeedbackArea.innerHTML = `<p>${data.email_error}</p>`;
            }
        });
    }
});

showPasswordToggle.addEventListener("click", handleToggleInput);