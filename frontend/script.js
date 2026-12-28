
const searchBtn = document.getElementById("searchBtn");

searchBtn.addEventListener("click", getWeather);


function getWeatherIcon(code) {

    if (code === 0) {
        return "☀️";
    }
    else if (code === 1 || code === 2) {
        return "🌤️";
    }
    else if (code === 3) {
        return "☁️";
    }
    else if (code === 45 || code === 48) {
        return "🌫️";
    }
    else if (code >= 51 && code <= 67) {
        return "🌧️";
    }
    else if (code >= 71 && code <= 77) {
        return "❄️";
    }
    else if (code >= 80 && code <= 82) {
        return "🌦️";
    }
    else if (code >= 85 && code <= 86) {
        return "🌨️";
    }
    else if (code >= 95 && code <= 99) {
        return "⛈️";
    }
    else {
        return "🌡️";
    }
}

function displayForecast(forecast) {

    const forecastContainer =
        document.getElementById("forecastContainer");

    forecastContainer.innerHTML = "";

    forecast.forEach(day => {

        const date = new Date(day.date + "T00:00:00");

        const dayName = date.toLocaleDateString("en-US", {
            weekday: "short"
        });

        const icon = getWeatherIcon(day.weather_code);

        const card = document.createElement("div");

        card.className = "forecast-card";

        card.innerHTML = `
            <p>${dayName}</p>

            <div class="forecast-icon">${icon}</div>

            <p>${day.condition}</p>

            <p class="forecast-temperature">
                ${day.max_temperature}° / ${day.min_temperature}°
            </p>
        `;

        forecastContainer.appendChild(card);

    });
}
async function getWeather() {

    const city = document.getElementById("cityInput").value;

    const errorMessage = document.getElementById("errorMessage");

    if (city.trim() === "") {
        errorMessage.innerText = "Please enter a city name";
        return;
    }

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/weather?city=${encodeURIComponent(city)}`
        );

        const data = await response.json();

        if (!response.ok || data.error) {
            throw new Error(data.error || "Unable to fetch weather");
        }

        document.getElementById("cityName").innerText = data.city;

        document.getElementById("temperature").innerText =
            data.temperature + "°C";

        document.getElementById("condition").innerText =
            data.condition;
        document.getElementById("weatherIcon").innerText =
    getWeatherIcon(data.weather_code);
        document.getElementById("humidity").innerText =
            data.humidity + "%";

        document.getElementById("windSpeed").innerText =
            data.wind_speed + " km/h";
        displayForecast(data.forecast);
        errorMessage.innerText = "";

    }

    catch (error) {

        errorMessage.innerText = error.message;

    }

}
