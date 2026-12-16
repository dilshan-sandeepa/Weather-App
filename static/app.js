const form = document.getElementById('search');
const cityInput = document.getElementById('city');
const message = document.getElementById('message');
const result = document.getElementById('result');
let units = localStorage.getItem('units') || 'metric';
let lastCity = localStorage.getItem('city') || '';

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const $ = (id) => document.getElementById(id);

function setUnits(u) {
  units = u;
  localStorage.setItem('units', u);
  document.querySelectorAll('.units button').forEach((b) => b.classList.toggle('on', b.dataset.units === u));
}

async function load(city) {
  message.textContent = 'Loading…';
  result.hidden = true;
  try {
    const r = await fetch(`/api/weather?city=${encodeURIComponent(city)}&units=${units}`);
    const w = await r.json();
    if (!r.ok) throw new Error(w.error || 'Something went wrong.');
    lastCity = city;
    localStorage.setItem('city', city);
    show(w);
    message.textContent = '';
  } catch (e) {
    message.textContent = e.message;
  }
}

function show(w) {
  const { place, units: u, current: c } = w;
  $('place').textContent = [place.name, place.region, place.country].filter(Boolean).join(', ');
  $('desc').textContent = c.description;
  $('icon').textContent = c.icon;
  $('temp').textContent = `${c.temp}${u.temp}`;
  $('feels').textContent = `${c.feels_like}${u.temp}`;
  $('humidity').textContent = `${c.humidity}%`;
  $('wind').textContent = `${c.wind} ${u.wind}`;
  $('forecast').innerHTML = w.forecast.map((d) => `
    <div class="day"><strong>${esc(d.weekday)}</strong><span class="ico" title="${esc(d.description)}">${d.icon}</span>
    <span>${d.max}${u.temp} <small>${d.min}${u.temp}</small></span><small>💧 ${d.rain}%</small></div>`).join('');
  result.hidden = false;
}

form.addEventListener('submit', (e) => { e.preventDefault(); load(cityInput.value); });
document.querySelectorAll('.units button').forEach((b) => b.addEventListener('click', () => {
  setUnits(b.dataset.units);
  if (lastCity) load(lastCity);
}));

setUnits(units);
if (lastCity) { cityInput.value = lastCity; load(lastCity); }
