import Inputmask from "inputmask";

var selector = document.getElementById("phoneFF");

var im = new Inputmask("+7 (999) 99-99-999");
im.mask(selector);