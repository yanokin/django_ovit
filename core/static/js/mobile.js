let burger = document.querySelectorAll('.burger__line');

document.querySelector(".burger").addEventListener("click", function() {
  document.querySelector(".nav").classList.add("active");
  document.body.style.overflow = "hidden";
  document.querySelector(".burger").classList.add("active_btn");
  document.querySelector(".burger_close").classList.add("active_btn");
  burger.forEach(function(btn) {btn.classList.add('active_line')});
})

document.querySelector(".burger_close").addEventListener("click", function() {
  document.querySelector(".nav").classList.remove("active");
  document.body.style.overflow = "auto";
  document.querySelector(".burger").classList.remove("active_btn");
  document.querySelector(".burger_close").classList.remove("active_btn");
  burger.forEach(function(btn) {btn.classList.remove('active_line')});
})

document.querySelector(".nav__link").addEventListener("click", function() {
  document.body.style.overflow = "auto";
  document.querySelector(".nav").classList.remove("active");
  document.querySelector(".burger").classList.remove("active_btn");
  document.querySelector(".burger_close").classList.remove("active_btn");
  burger.forEach(function(btn) {btn.classList.remove('active_line')});
})