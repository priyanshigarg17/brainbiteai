let userId = null;
let lastCategory = null;

async function signup() {
  const res = await fetch("http://127.0.0.1:8000/signup", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      name: signupName.value,
      email: signupEmail.value,
      password: signupPassword.value
    })
  });
  alert("Signup done. Now login.");
}

async function login() {
  const res = await fetch("http://127.0.0.1:8000/login", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      email: loginEmail.value,
      password: loginPassword.value
    })
  });
  const data = await res.json();
  userId = data.user_id;
  localStorage.setItem("user_id", userId);
  window.location.href = "dashboard.html";
}

async function predict() {
  const payload = {
    user_id: localStorage.getItem("user_id"),
    mood: mood.value,
    sleep_hours: Number(sleep.value),
    energy_level: Number(energy.value),
    hunger: Number(hunger.value),
    time_slot: time.value,
    next_task: task.value
  };

  const res = await fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(payload)
  });

  const data = await res.json();
  lastCategory = data.food_category;

  document.getElementById("result").style.display = "block";
  food.innerText = "Suggested: " + data.suggested;
  energyImpact.innerText = "Energy Impact: " + data.energy_impact;
  productivity.innerText = "Productivity Score: " + data.productivity_score;
}

async function sendFeedback() {
  await fetch("http://127.0.0.1:8000/feedback", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      user_id: localStorage.getItem("user_id"),
      selected_dish: dish.value,
      food_category: lastCategory,
      focus_after: focus.value,
      energy_after: energyAfter.value
    })
  });

  alert("Feedback saved. Thank you!");
}
