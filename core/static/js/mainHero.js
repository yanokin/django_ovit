var textField = document.getElementById("hero__header");
var textMassive = [
    "СИСТЕМА УМНЫЙ ДОМ",
    "Аренда 1С в облаке",
    "РАЗРАБОТКА WEB - САЙТОВ",
    "Лицензии 1С",
];
var i = 0;

function changeText(el, text) {
    el.textContent = text;
}

setInterval(function () {
    textField.style.opacity = 0;
    setTimeout(function () {
        textField.textContent = textMassive[i];
        textField.style.opacity = 1;
    }, 1000);
    if (i < textMassive.length - 1) {
        i++;
    } else {
        i = 0;
    }
}, 3000);
