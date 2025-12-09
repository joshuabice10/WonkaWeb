"use strict";

const entrantName = document.querySelector("#entrant-name");
const entrantAge = document.querySelector("#entrant-age");
const guestName = document.querySelector("#guest-name");
const submitBtn = document.querySelector(".submit-button");
const ticketContainer = document.querySelector(".tickets-container");

function load() {
  ticketContainer.innerHTML = "";

  fetch("http://127.0.0.1:5000/tickets").then(function (response) {
    response.json().then(function (data) {
      data.forEach((ticket) => loadTickets(ticket));
    });
  });
}

function loadTickets(ticket) {
  const dayOfTheWeek = new Date().getDay();

  if (dayOfTheWeek === ticket.random_token) {
    const goldTicketHTMl = `
            <div class="ticket-header">
              <h3>Golden Ticket</h3>
            </div>
            <div class="ticket-body">
              <div class="ticket-info">
                <span class="info-label">Entrant:</span>
                <span class="info-value">${ticket.entrant_name}</span>
              </div>
              <div class="ticket-info">
                <span class="info-label">Age:</span>
                <span class="info-value">${ticket.entrant_age}</span>
              </div>
              <div class="ticket-info">
                <span class="info-label">Guest:</span>
                <span class="info-value">${ticket.guest_name}</span>
              </div>
            </div>
            <div class="ticket-footer">
            </div>`;

    const ticketDiv = document.createElement("div");
    ticketDiv.classList.add("ticket", "golden-ticket");
    ticketDiv.innerHTML = goldTicketHTMl.trim();
    ticketContainer.append(ticketDiv);
  } else {
    const regularTicketHTMl = `
            <div class="ticket-header">
              <h3>Entry Ticket</h3>
            </div>
            <div class="ticket-body">
              <div class="ticket-info">
                <span class="info-label">Entrant:</span>
                <span class="info-value">${ticket.entrant_name}</span>
              </div>
              <div class="ticket-info">
                <span class="info-label">Age:</span>
                <span class="info-value">${ticket.entrant_age}</span>
              </div>
              <div class="ticket-info">
                <span class="info-label">Guest:</span>
                <span class="info-value">${ticket.guest_name}</span>
              </div>
            </div>
            <div class="ticket-footer">
            </div>`;

    const ticketDiv = document.createElement("div");
    ticketDiv.classList.add("ticket", "regular-ticket");
    ticketDiv.innerHTML = regularTicketHTMl.trim();
    ticketContainer.append(ticketDiv);
  }
}

function addNewTicket() {
  createSessionID().then(function (sessionCreated) {
    if (!sessionCreated) return;

    let fieldEntrantName = entrantName.value;
    let fieldEntrantAge = entrantAge.value;
    let fieldGuestName = guestName.value;

    let data = "entrant_name=" + encodeURIComponent(fieldEntrantName);
    data += "&entrant_age=" + encodeURIComponent(fieldEntrantAge);
    data += "&guest_name=" + encodeURIComponent(fieldGuestName);

    let apiUrl = null;
    let submitBtnText = submitBtn.value;

    if (submitBtnText === "Confirm Changes") {
      var submitMethod = "PUT";
      apiUrl = `http://127.0.0.1:5000/tickets/${editID}`;
      submitBtn.textContent = "Create Ticket";
    } else {
      var submitMethod = "POST";
      apiUrl = "http://127.0.0.1:5000/tickets";
    }

    fetch(apiUrl, {
      method: submitMethod,
      body: data,
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
      },
    }).then(function () {
      load();
    });

    reset_form();
  });
}

function createSessionID() {
  return fetch("http://127.0.0.1:5000/sessions", {
    headers: {
      Authorization: authorizationHeader(),
    },
  }).then(function (response) {
    if (response.status == 200) {
      return response.json().then(function (session) {
        localStorage.setItem("sessionID", session.id);
        return true;
      });
    } else if (response.status == 403) {
      return response.text().then(function (message) {
        console.log("Before the alert");
        alert(message);
        return false;
      });
    }
  });
}

function authorizationHeader() {
  let sessionID = localStorage.getItem("sessionID");
  if (sessionID) {
    return "Bearer " + sessionID;
  } else {
    return null;
  }
}

function reset_form() {
  entrantName.value = "";
  entrantAge.value = "";
  guestName.value = "";
}

submitBtn.addEventListener("click", addNewTicket);

load();
