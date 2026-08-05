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
[].forEach.call(a("a.nav-link"), function(elem) {
  elem.onclick = function() {
    s("a.active").classList.remove("active");
    elem.classList.add("active");
    var icon = elem.querySelector("svg use");
    s("iframe").src = "/entry/?display=" + (icon ? icon.getAttribute("xlink:href").slice(1)
                                                  : elem.getAttribute("data-display"));
  };
});
var inputname = {"bloodpressure":["Systolic","Diastolic","Pulse"],"oximetry":["Oximetry","Pulse"],"temperature":["Temperature"],"glucose":["Glucose"],"medication":["Medicine","Dosage"]};
if (s("button#add")) {
  s("button#add").onclick = () => {
    var type = new URL(window.location.href).searchParams.get("display");
    window.location.href = `/entry?form=${type}`;
  };
}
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
