const driverSelect = document.getElementById("driverSelect");
const ctx = document.getElementById("speedChart").getContext("2d");

let chart;

fetch("http://localhost:5000/drivers")
.then(res => res.json())
.then(drivers => {

drivers.forEach(d => {
let option = document.createElement("option");
option.value = d;
option.text = d;
driverSelect.appendChild(option);
});

loadTelemetry(drivers[0]);

});

driverSelect.addEventListener("change", () => {
loadTelemetry(driverSelect.value);
});

function loadTelemetry(driver){

fetch(`http://localhost:5000/telemetry/${driver}`)
.then(res => res.json())
.then(data => {

if(chart) chart.destroy();

chart = new Chart(ctx,{
type:'line',
data:{
labels:data.distance,
datasets:[{
label:'Speed',
data:data.speed
}]
}
});

});

}