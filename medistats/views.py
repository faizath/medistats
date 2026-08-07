from django.http import HttpRequest, HttpResponse
from django.core.exceptions import PermissionDenied
from django.shortcuts import render
from django.utils.html import escape
from .models import medistatsData
from hashlib import sha256, sha512
import time as time
import base64
import json
import datetime
import requests
import urllib.parse
import uuid

CATEGORIES = ("bloodpressure", "oximetry", "temperature", "glucose", "medication")

def index(request):
   if request.user.is_authenticated:
      query = medistatsData.objects.filter(username=request.user.username)
      if len(query) == 0:
         new_user = medistatsData(username=request.user.username)
         new_user.save()
   return render(request,("index.html"),{})

def log(request):
   if request.user.is_authenticated:
      title = {"bloodpressure":"Blood Pressure","oximetry":"Oximetry","temperature":"Temperature","glucose":"Glucose","medication":"Medication"}
      if request.method == "POST" and request.POST.get('update') in CATEGORIES:
         category = request.POST["update"]
         update_data = medistatsData.objects.get(username=request.user.username)
         update_json = json.loads(update_data.data)
         new_entry = json.loads(request.POST["value"])
         entry_id = request.POST.get('id')
         if entry_id:
            # Edit: replace the matching entry in place, preserving its id and
            # original date. No match -> no-op (nothing written).
            for i, existing in enumerate(update_json[category]):
               if existing.get('id') == entry_id:
                  new_entry['id'] = entry_id
                  new_entry['date'] = existing.get('date', new_entry.get('date'))
                  update_json[category][i] = new_entry
                  break
         else:
            # Add: assign a fresh server-side id.
            new_entry['id'] = uuid.uuid4().hex
            update_json[category].append(new_entry)
         update_data.data = json.dumps(update_json)
         update_data.save()
         response = HttpResponse(status=302)
         response['Location'] = '/entry/?display=' + category
         return response
      elif request.method == "POST" and request.POST.get('delete') in CATEGORIES and request.POST.get('id'):
         category = request.POST["delete"]
         update_data = medistatsData.objects.get(username=request.user.username)
         update_json = json.loads(update_data.data)
         update_json[category] = [e for e in update_json[category] if e.get('id') != request.POST["id"]]
         update_data.data = json.dumps(update_json)
         update_data.save()
         response = HttpResponse(status=302)
         response['Location'] = '/entry/?display=' + category
         return response
      elif request.GET.get('form') and (request.GET["form"] == "bloodpressure" or request.GET["form"] == "oximetry" or request.GET["form"] == "temperature" or request.GET["form"] == "glucose" or request.GET["form"] == "medication"):
         inputs = {"bloodpressure":3,"oximetry":2,"temperature":1,"glucose":1,"medication":2}
         inputname = {"bloodpressure":["Systolic","Diastolic","Pulse"],"oximetry":["Oximetry","Pulse"],"temperature":["Temperature"],"glucose":["Glucose"],"medication":["Medicine","Dosage"]}
         inputtype = {"bloodpressure":["number","number","number"],"oximetry":["number","number"],"temperature":["number"],"glucose":["number"],"medication":["text","text"]}
         placeholders = {"bloodpressure":["mmHg","mmHg","bpm"],"oximetry":["% Sp O₂","bpm"],"temperature":["ᵒC"],"glucose":["mmol/L"],"medication":["",""]}
         # Optional edit: prefill inputs from the entry whose id matches ?id=.
         edit_id = request.GET.get('id') or ""
         existing = None
         if edit_id:
            form_data = medistatsData.objects.get(username=request.user.username)
            for entry in json.loads(form_data.data)[request.GET["form"]]:
               if entry.get('id') == edit_id:
                  existing = entry
                  break
         inputtemplate = ""
         for i in range(inputs[request.GET["form"]]):
            field = inputname[request.GET["form"]][i].lower()
            value = escape(str(existing.get(field, ""))) if existing else ""
            inputtemplate += f'\
            <div class="form-floating mb-3 input-group">\n\
                  <input type="{inputtype[request.GET["form"]][i]}" name="{field}" value="{value}" class="form-control rounded-3" id="floatingInput" placeholder="{inputname[request.GET["form"]][i]}">\n\
                  <label for="floatingInput">{inputname[request.GET["form"]][i]}</label>\n\
                  <div class="input-group-append">\n\
                     <span class="input-group-text h-100">{placeholders[request.GET["form"]][i]}</span>\n\
                  </div>\
            </div>'
         return render(request,("form.html"),{
            "title":title[request.GET["form"]],
            "inputtemplate":inputtemplate,
            "comment":existing.get("comment", "") if existing else "",
            "edit_id":edit_id
         })
      elif request.GET.get('display') and (request.GET["display"] == "bloodpressure" or request.GET["display"] == "oximetry" or request.GET["display"] == "temperature" or request.GET["display"] == "glucose" or request.GET["display"] == "medication"):
         data = medistatsData.objects.get(username=request.user.username)
         data_json = json.loads(data.data)[request.GET["display"]]
         output = ""
         print(1)
         if len(data_json) == 0:
            print(2)
            output += "No data found"
         else:
            # <tr><th>No</th><th>Date</th><th>Player</th><th>Bot</th><th>Result</th></tr>
            category = request.GET["display"]
            output += "<thead><tr>"
            for heading in data_json[0]:
               if heading == "id":
                  continue
               output += f"<th>{escape(heading.capitalize())}</th>"
            output += "<th>Actions</th></tr></thead><tbody>"
            for item in data_json:
               output += "<tr>"
               for topic in item:
                  if topic == "id":
                     continue
                  output += f"<td>{escape(item[topic])}</td>"
               eid = escape(item.get("id", ""))
               output += f'<td class="text-nowrap"><a class="btn btn-sm btn-outline-primary me-1" href="/entry/?form={category}&id={eid}">Edit</a><button type="button" class="btn btn-sm btn-outline-danger del-btn" data-cat="{category}" data-id="{eid}">Delete</button></td>'
               output += "</tr>"
            output += "</tbody>"
         return render(request,("display.html"),{
            "title":title[request.GET["display"]],
            "output":output
         })
   else:
      return render(request,("display.html"),{
         "title":"You're not logged in!",
         "output":"Login to use this application"
      })

