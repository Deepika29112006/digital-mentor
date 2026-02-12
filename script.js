console.log("JavaScript loaded successfully");

// 🌞 Time-based Greeting
window.onload = function () {
    const hour = new Date().getHours();
    let greeting = "Welcome!";

    if (hour < 12) {
        greeting = "🌅 Good Morning, Stay Focused!";
    } else if (hour < 18) {
        greeting = "🌞 Good Afternoon, Keep Going!";
    } else {
        greeting = "🌙 Good Evening, Time to Revise!";
    }

    const greetBox = document.getElementById("greeting");
    if (greetBox) {
        greetBox.innerText = greeting;
    }

    // Highlight active navbar link
    const links = document.querySelectorAll(".nav-links a");
    links.forEach(link => {
        if (link.href === window.location.href) {
            link.classList.add("active");
        }
    });
};

// 👁️ Toggle Daily Plan
function togglePlan() {
    const plan = document.getElementById("dailyPlan");
    if (!plan) return;

    plan.style.display = (plan.style.display === "none") ? "grid" : "none";
}

// 🔄 Change Motivation Quote
let lastIndex = -1;
function changeQuote() {
    const quotes = [
        "Small steps every day lead to big success.",
        "Discipline today builds freedom tomorrow.",
        "Consistency is your superpower.",
        "Focus on progress, not perfection.",
        "You are building your future today."
    ];

    let index;
    do {
        index = Math.floor(Math.random() * quotes.length);
    } while (index === lastIndex);

    lastIndex = index;
    document.getElementById("quote").innerText = quotes[index];
}
