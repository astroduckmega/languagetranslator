document.addEventListener('DOMContentLoaded', function () {
    const snowfallContainer = document.querySelector('.snowfall');
    const maxSnowflakes = 50; // Limit the number of snowflakes
    let currentSnowflakes = 0;

    function createSnowflake() {
        if (currentSnowflakes < maxSnowflakes) {
            const snowflake = document.createElement('div');
            snowflake.className = 'snowflake';
            snowflake.style.left = Math.random() * 100 + 'vw';
            snowflake.style.animationDuration = Math.random() * 3 + 2 + 's';
            snowflake.innerHTML = '*';
            snowflake.style.color = 'white';
            snowfallContainer.appendChild(snowflake);
            currentSnowflakes++;

            snowflake.addEventListener('animationend', () => {
                snowflake.remove();
                currentSnowflakes--;
                createSnowflake(); // Create a new snowflake after one is removed
            });
        }
    }

    // Create initial snowflakes
    for (let i = 0; i < 10; i++) {
        createSnowflake();
    }
});