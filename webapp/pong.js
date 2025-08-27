window.addEventListener("DOMContentLoaded", () => {
  if (window.Telegram && Telegram.WebApp.initDataUnsafe?.user) {
    const user = Telegram.WebApp.initDataUnsafe.user;

    console.log("Telegram user:", user);

    const usernameEl = document.getElementById("username");
    const avatarEl = document.getElementById("avatar");
    const userInfoEl = document.getElementById("user-info");

    if (user.first_name) {
      usernameEl.textContent = user.first_name;
    } else {
      usernameEl.textContent = "Гость";
    }

    if (user.photo_url) {
      avatarEl.src = user.photo_url;
    } else {
      avatarEl.src = "https://via.placeholder.com/64?text=?";keyboard
    }

    userInfoEl.style.display = "flex";
  } else {
    console.warn("Telegram WebApp user data not found.");
  }
});

const bounceSound = new Audio("bounce.wav");
function playBounceSound() {
  bounceSound.currentTime = 0;
  bounceSound.play();
}


