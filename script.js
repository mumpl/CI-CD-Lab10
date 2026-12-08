
const form = document.getElementById("registrationForm");
const message = document.getElementById("message");

form.addEventListener("submit", function(event) {
    event.preventDefault();

    message.textContent = "Регистрация успешно завершена!";
    form.reset();
});
