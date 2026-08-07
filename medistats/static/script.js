var s = (elem) => {
  return document.querySelector(elem);
};
var a = (elem) => {
  return document.querySelectorAll(elem);
};
(function () {
  'use strict'
  var tooltipTriggerList = [].slice.call(a('[data-bs-toggle="tooltip"]'))
  tooltipTriggerList.forEach(function (tooltipTriggerEl) {
    new bootstrap.Tooltip(tooltipTriggerEl)
  })
})();

// Hamburger: open/close the off-canvas sidebar drawer on mobile
(function () {
  var toggle = s("#sidebarToggle");
  var sidebar = s("#sidebar");
  var backdrop = s("#sidebarBackdrop");
  if (!toggle || !sidebar || !backdrop) return;
  function setOpen(open) {
    sidebar.classList.toggle("sidebar-open", open);
    backdrop.classList.toggle("show", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }
  toggle.addEventListener("click", function () {
    setOpen(!sidebar.classList.contains("sidebar-open"));
  });
  backdrop.addEventListener("click", function () {
    setOpen(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") setOpen(false);
  });
})();

[].forEach.call(a("a.nav-link"), function(elem) {
  elem.onclick = function() {
    s("a.active").classList.remove("active");
    elem.classList.add("active");
    var icon = elem.querySelector("svg use");
    s("iframe").src = "/entry/?display=" + (icon ? icon.getAttribute("xlink:href").slice(1)
                                                  : elem.getAttribute("data-display"));
    // Close the mobile drawer after picking a section
    if (s("#sidebar")) s("#sidebar").classList.remove("sidebar-open");
    if (s("#sidebarBackdrop")) s("#sidebarBackdrop").classList.remove("show");
  };
});
var inputname = {"bloodpressure":["Systolic","Diastolic","Pulse"],"oximetry":["Oximetry","Pulse"],"temperature":["Temperature"],"glucose":["Glucose"],"medication":["Medicine","Dosage"]};
if (s("button#add")) {
  s("button#add").onclick = () => {
    var type = new URL(window.location.href).searchParams.get("display");
    window.location.href = `/entry?form=${type}`;
  };
}
[].forEach.call(a("button.del-btn"), function(btn) {
  btn.onclick = function() {
    if (!confirm("Delete this entry?")) return;
    s("#deleteCat").value = btn.getAttribute("data-cat");
    s("#deleteId").value = btn.getAttribute("data-id");
    s("#deleteForm").submit();
  };
});
if (s("form#form")) {
  s("form#form").onsubmit = (e) => {
    e.preventDefault();
    var type = new URL(window.location.href).searchParams.get("form");
    newlog = {};
    newlog["date"] = new Date().toString();
    for (i in inputname[type]) {
      newlog[inputname[type][i].toLowerCase()] = s(`input[name='${inputname[type][i].toLowerCase()}']`).value;
    }
    newlog["comment"] = s("input#floatingComment").value;
    var form = s("form#form");
    var u = document.createElement("input"); u.type = "hidden"; u.name = "update"; u.value = type; form.appendChild(u);
    var v = document.createElement("input"); v.type = "hidden"; v.name = "value"; v.value = JSON.stringify(newlog); form.appendChild(v);
    form.submit();
  };
}
