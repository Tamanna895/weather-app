const form = document.getElementById('weather-form');
const cityInput = document.getElementById('city-input');
const errorMessage = document.getElementById('error-message');
const weatherCard = document.getElementById('weather-card');
const cityName = document.getElementById('city-name');
const weatherIcon = document.getElementById('weather-icon');
const weatherDescription = document.getElementById('weather-description');
const temperature = document.getElementById('temperature');
const humidity = document.getElementById('humidity');
const windSpeed = document.getElementById('wind-speed');

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const city = cityInput.value.trim();
  if (!city) {
    showError('Please enter a city name.');
    return;
  }

  showError();
  weatherCard.classList.add('hidden');

  try {
    const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
    if (!response.ok) {
      const { detail } = await response.json();
      throw new Error(detail || 'Unable to fetch weather.');
    }

    const data = await response.json();
    cityName.textContent = data.city;
    weatherDescription.textContent = data.description;
    weatherIcon.src = data.icon;
    weatherIcon.alt = data.description;
    temperature.textContent = `${data.temperature_celsius.toFixed(1)} °C`;
    humidity.textContent = `${data.humidity}%`;
    windSpeed.textContent = `${data.wind_speed} m/s`;
    weatherCard.classList.remove('hidden');
  } catch (error) {
    showError(error.message || 'Unable to fetch weather.');
  }
});

function showError(message = '') {
  if (message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
  } else {
    errorMessage.textContent = '';
    errorMessage.classList.add('hidden');
  }
}
