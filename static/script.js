// ===================== Panel Toggle for Login/Register =====================
const togglePanels = document.querySelectorAll('.toggle-panel');
const leftPanel = document.querySelector('.left-panel');
const rightPanel = document.querySelector('.right-panel');

togglePanels.forEach(btn => {
    btn.addEventListener('click', () => {
        leftPanel.classList.toggle('active');
        rightPanel.classList.toggle('active');
    });
});

// ===================== Input Focus Animation =====================
const inputs = document.querySelectorAll('input');
inputs.forEach(input => {
    input.addEventListener('focus', () => {
        input.style.boxShadow = "0 0 15px #ffeb3b";
    });
    input.addEventListener('blur', () => {
        input.style.boxShadow = "none";
    });
});

// ===================== Confetti Effect =====================
function createConfetti() {
    const confettiContainer = document.querySelector('.confetti');
    for (let i = 0; i < 150; i++) {
        const confetto = document.createElement('div');
        confetto.classList.add('confetto');
        confetto.style.left = Math.random() * 100 + 'vw';
        confetto.style.animationDuration = 2 + Math.random() * 3 + 's';
        confetto.style.background = `hsl(${Math.random() * 360}, 100%, 50%)`;
        confettiContainer.appendChild(confetto);

        setTimeout(() => {
            confetto.remove();
        }, 5000);
    }
}

// Trigger confetti if flash message exists
document.addEventListener('DOMContentLoaded', () => {
    const successFlash = document.querySelector('.flash-success');
    if(successFlash) createConfetti();
});

// ===================== Dashboard Counters =====================
function animateCounter(id, target) {
    const element = document.getElementById(id);
    let count = 0;
    const increment = target / 100;
    const interval = setInterval(() => {
        count += increment;
        if(count >= target) {
            count = target;
            clearInterval(interval);
        }
        element.innerText = Math.floor(count);
    }, 20);
}

document.addEventListener('DOMContentLoaded', () => {
    const counters = document.querySelectorAll('.counter');
    counters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-target'));
        animateCounter(counter.id, target);
    });
});

// ===================== Tooltip =====================
const tooltipElems = document.querySelectorAll('[data-tooltip]');
tooltipElems.forEach(el => {
    el.addEventListener('mouseenter', () => {
        let tooltip = document.createElement('div');
        tooltip.className = 'tooltip';
        tooltip.innerText = el.getAttribute('data-tooltip');
        el.appendChild(tooltip);
        setTimeout(() => { tooltip.style.opacity = 1; }, 100);
    });
    el.addEventListener('mouseleave', () => {
        const tooltip = el.querySelector('.tooltip');
        if(tooltip) tooltip.remove();
    });
});

// ===================== Chart.js Example =====================
const ctx = document.getElementById('dashboardChart');
if(ctx){
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Jan','Feb','Mar','Apr','May','Jun','Jul'],
            datasets: [{
                label: 'Sales',
                data: [120, 150, 180, 170, 200, 230, 250],
                backgroundColor: 'rgba(255,235,59,0.2)',
                borderColor: 'rgba(255,235,59,1)',
                borderWidth: 2,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: { color: '#fff' }
                }
            },
            scales: {
                x: { ticks: { color: '#fff' }, grid: { color: 'rgba(255,255,255,0.1)' } },
                y: { ticks: { color: '#fff' }, grid: { color: 'rgba(255,255,255,0.1)' } }
            }
        }
    });
}

// ===================== Animated Button Click =====================
const btns = document.querySelectorAll('.btn');
btns.forEach(btn => {
    btn.addEventListener('mousedown', () => {
        btn.style.transform = 'scale(0.95) rotate(-1deg)';
    });
    btn.addEventListener('mouseup', () => {
        btn.style.transform = 'scale(1) rotate(0deg)';
    });
});
