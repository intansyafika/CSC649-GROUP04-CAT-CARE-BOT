var button = document.getElementById("chat-button");
var box = document.getElementById("chat-box");

button.addEventListener("click", function () {
    box.classList.toggle("open");
});