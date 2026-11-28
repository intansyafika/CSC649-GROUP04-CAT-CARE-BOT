var button = document.getElementById("chat-button");
var box = document.getElementById("chat-box");
var sizeButton = document.getElementById("chat-size");

button.addEventListener("click", function () {
    box.classList.toggle("open");
});

sizeButton.addEventListener("click", function () {
    document.body.classList.toggle("chat-big");
});