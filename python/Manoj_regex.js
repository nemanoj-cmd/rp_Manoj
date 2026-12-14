/*
Filename:           Manoj_regex.js
Coded By:           Neha Manoj
Date Submitted:     12/9/26
Description:        test regex patterns for first name, last name and email address.
*/


function isEmptyOrSpaces(firstName, lastName, email) {  // returns true if any of the inputs are empty or have only spaces
    return firstName === null || firstName.match(/^ *$/) !== null ||
           lastName === null || lastName.match(/^ *$/) !== null ||
           email === null || email.match(/^ *$/) !== null;
}

function validation(firstName, lastName, email) {   // compares each input to the regex pattern; names have the same pattern, and email has a different pattern with specific domain and extension requirements
    let firstNameRegex = /^[a-zA-Z]+$/;
    let lastNameRegex = /^[a-zA-Z]+$/;
    let emailRegex = /^[a-zA-Z0-9]+@[ctemc|gmail|yahoo]\.[org|com|edu]$/;       // format of the email is defined

    if (isEmptyOrSpaces(firstName, lastName, email)) {  // ensures using the isEmptyOrSpaces function that the inputs are not empty
        console.log("Please complete all fields.");
        return false;   
    }

    if (!firstNameRegex.test(firstName)) {
        console.log("First name can only contain letters.");    //tests each input with the regex pattern and returns false if it does not match
        return false;
    } else if (!lastNameRegex.test(lastName)) {
        console.log("Last name can only contain letters.");
        return false;       
    } else if (!emailRegex.test(email)) {
        console.log("Invalid email format.");
        return false;
    } 
    
    console.log("All inputs have been validated.");             // if all inputs are valid, log a message and return true
    return true;
}

let firstName = "Neha";
let lastName = "Manoj";                                         // test inputs here
let email = "nemanoj@ctemc.org";
validation(firstName, lastName, email);                         // call function here