// Como en FPDAM: segunda barra con los módulos del curso abierto y menú lateral limitado al módulo activo.
// FP_CURSOS lo escribe montar_web.py en partes.js: {"1º DAM": [{ruta: "SI/", nombre: "SI · Sistemas informáticos"}, …]}
(function () {
  function raizDelSitio() {
    var logo = document.querySelector(".md-header__button.md-logo");
    return new URL(logo ? logo.getAttribute("href") : "./", window.location.href);
  }

  function cursoAbierto(raiz) {
    var ruta = window.location.pathname;
    for (var curso in FP_CURSOS) {
      var dentro = FP_CURSOS[curso].some(function (m) {
        return ruta.indexOf(new URL(m.ruta, raiz).pathname) === 0;
      });
      if (dentro) return curso;
    }
    return null;
  }

  function pintarSubbarra() {
    var vieja = document.querySelector(".fp-subtabs");
    if (vieja) vieja.remove();
    var raiz = raizDelSitio();
    var curso = cursoAbierto(raiz);
    document.body.classList.toggle("fp-con-subbarra", !!curso);
    if (!curso) return;
    var ruta = window.location.pathname;
    var barra = document.createElement("nav");
    barra.className = "fp-subtabs";
    barra.setAttribute("aria-label", "Módulos del curso");
    var lista = document.createElement("ul");
    lista.className = "fp-subtabs__list md-grid";
    FP_CURSOS[curso].forEach(function (m) {
      var url = new URL(m.ruta, raiz);
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = url.href;
      a.textContent = m.nombre;
      if (ruta.indexOf(url.pathname) === 0) a.className = "fp-subtabs__activo";
      li.appendChild(a);
      lista.appendChild(li);
    });
    barra.appendChild(lista);
    var header = document.querySelector(".md-header");
    if (header) header.appendChild(barra);
  }

  function limitarMenuAlModulo() {
    // En la pestaña de un curso, en el menú lateral solo queda el módulo abierto
    if (!cursoAbierto(raizDelSitio())) return;
    var secciones = document.querySelectorAll(
      ".md-nav--primary > .md-nav__list > .md-nav__item--active > nav > .md-nav__list > .md-nav__item"
    );
    if (secciones.length < 2) return;
    var hayActivo = Array.prototype.some.call(secciones, function (s) {
      return s.classList.contains("md-nav__item--active");
    });
    if (!hayActivo) return;
    secciones.forEach(function (s) {
      if (!s.classList.contains("md-nav__item--nested")) return;
      s.style.display = s.classList.contains("md-nav__item--active") ? "" : "none";
    });
  }

  function indicePlegable() {
    // Como en FPDAM: el índice de la página abierta se pliega con la flecha
    var enlace = document.querySelector(".md-nav--primary .md-nav__item--active > a.md-nav__link--active");
    if (!enlace || !enlace.parentElement.querySelector(":scope > nav.md-nav--secondary")) return;
    var item = enlace.parentElement;
    item.classList.add("fp-indice");
    enlace.setAttribute("aria-expanded", "true");
    if (!enlace.querySelector(".md-nav__icon")) {
      var icono = document.createElement("span");
      icono.className = "md-nav__icon md-icon";
      enlace.appendChild(icono);
    }
    enlace.addEventListener("click", function (e) {
      if (!window.matchMedia("(min-width: 76.25em)").matches) return;
      if (!e.target.closest(".md-nav__icon")) return;
      e.preventDefault();
      var plegado = item.classList.toggle("fp-indice-plegado");
      enlace.setAttribute("aria-expanded", plegado ? "false" : "true");
    });
  }

  document$.subscribe(function () {
    pintarSubbarra();
    limitarMenuAlModulo();
    indicePlegable();
  });
})();
