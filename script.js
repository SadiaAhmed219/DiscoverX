let places = [];

const placesContainer = document.getElementById("placesContainer");
const modal = document.getElementById("bookingModal");

const placeTitle = document.getElementById("placeTitle");
const placeImg = document.getElementById("placeImg");

const result = document.getElementById("result");

let selectedPlace = null;


/* =========================
   LOAD PLACES FROM DATABASE
========================= */

fetch("http://127.0.0.1:8000/places")
    .then(response => response.json())
    .then(data => {

        places = data;

        loadPlaces();

        loadGuides();

    })
    .catch(error => {

        console.log("API Error:", error);

    });


/* =========================
        DISPLAY PLACES
========================= */

function loadPlaces(data = places) {

    placesContainer.innerHTML = "";


    data.forEach((place) => {


        placesContainer.innerHTML += `

        <div class="place-card">


            <img src="${place.image}" 
                 alt="${place.name}">


            <div class="place-content">


                <h3>${place.name}</h3>


                <p>
                📍 ${place.location}
                </p>


                <p>
                ⭐ ${place.rating}
                </p>


                <p>
                💰 ৳${place.cost}
                </p>



                <button onclick="openBooking(${place.id})">

                    Book Now

                </button>


            </div>


        </div>

        `;

    });

}



/* =========================
          SEARCH
========================= */


const searchInput = document.getElementById("searchInput");


if(searchInput){


searchInput.addEventListener("keyup",()=>{


    const value = searchInput.value.toLowerCase();

    const filtered = places.filter(place =>

        place.name.toLowerCase().includes(value)

    );

    loadPlaces(filtered);

});

}


/* =========================
        OPEN BOOKING
========================= */


function openBooking(placeId){


    selectedPlace = places.find(
        place => place.id === placeId
    );


    placeTitle.innerText = selectedPlace.name;

    placeImg.src = selectedPlace.image;

    modal.style.display = "block";

    updateSummary();
}


/* =========================
        CLOSE MODAL
========================= */


function closeModal(){

    modal.style.display = "none";

}


/* =========================
       UPDATE SUMMARY
========================= */


function updateSummary(){


    if(!selectedPlace)
        return;

    const day =
    document.getElementById("daySelect").value;

    const time =
    document.getElementById("timeSelect").value;

    const duration =
    document.getElementById("durationSelect").value;

    const guide =
    document.getElementById("guideSelect").value;


    let total = selectedPlace.cost;

    if(duration === "6 Hours"){

        total += 500;

    }

    if(duration === "Full Day"){

        total += 1000;

    }

    result.innerHTML = `
    <h3>Booking Summary</h3>

    <p>
    <b>📍 Place:</b>
    ${selectedPlace.name}
    </p>


    <p>
    <b>📅 Day:</b>
    ${day}
    </p>


    <p>
    <b>⏰ Time:</b>
    ${time}
    </p>


    <p>
    <b>⌛ Duration:</b>
    ${duration}
    </p>


    <p>
    <b>🧑 Guide:</b>
    ${guide}
    </p>


    <p>
    <b>💰 Total Cost:</b>
    ৳${total}
    </p>


    `;


}


/* =========================
       AUTO UPDATE
========================= */


document
.getElementById("daySelect")
.addEventListener("change",updateSummary);


document
.getElementById("timeSelect")
.addEventListener("change",updateSummary);


document
.getElementById("durationSelect")
.addEventListener("change",updateSummary);


document
.getElementById("guideSelect")
.addEventListener("change",updateSummary);


/* =========================
       CONFIRM BOOKING
========================= */

function confirmBooking() {

    if (!selectedPlace) {
        alert("Please select a place.");
        return;
    }

    const touristName = document.getElementById("touristName").value.trim();
    const touristPhone = document.getElementById("touristPhone").value.trim();

    const day = document.getElementById("daySelect").value;
    const time = document.getElementById("timeSelect").value;
    const duration = document.getElementById("durationSelect").value;

    const guideId = Number(document.getElementById("guideSelect").value);

    const paymentRadio = document.querySelector('input[name="payment"]:checked');

    if (!paymentRadio) {
        alert("Please select a payment method.");
        return;
    }

    const payment = paymentRadio.value;

    const trxNumber = document.getElementById("trxNumber").value.trim();

    if (
        touristName === "" ||
        touristPhone === "" ||
        trxNumber === ""
    ) {
        alert("Please fill all fields.");
        return;
    }

    let total = selectedPlace.cost;

    if (duration === "6 Hours") total += 500;
    if (duration === "Full Day") total += 1000;

    const bookingData = {

        tourist_name: touristName,
        phone: touristPhone,

        place_id: selectedPlace.id,

        day: day,
        time: time,
        duration: duration,

        guide_id: guideId,

        payment_method: payment,
        transaction_number: trxNumber,

        total_cost: total

    };

    console.log("Booking Data:", bookingData);

    fetch("http://127.0.0.1:8000/bookings", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(bookingData)

    })

    .then(async (response) => {

        const result = await response.json();

        console.log("Status:", response.status);
        console.log("Response:", result);

        if (!response.ok) {
            alert("Booking Failed\n\n" + JSON.stringify(result));
            return;
        }

        alert("🎉 Booking Saved Successfully!");

        closeModal();

    })

    .catch((error) => {

        console.error(error);

        alert("Connection Failed");

    });

}


/* =========================
       OUTSIDE CLICK CLOSE
========================= */


window.onclick = function(event){


    if(event.target === modal){

        closeModal();

    }
};

let guides = [];


function loadGuides(){

fetch("http://127.0.0.1:8000/guides")

.then(response=>response.json())

.then(data=>{

    guides = data;


    const guideSelect = document.getElementById("guideSelect");


    guideSelect.innerHTML="";


    data.forEach(guide=>{

        guideSelect.innerHTML += `

        <option value="${guide.id}">
        ${guide.name} ⭐${guide.rating}
        </option>

        `;

    });


})

.catch(error=>{

console.log("Guide API Error:",error);

});

}