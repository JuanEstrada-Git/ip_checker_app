const button = document.getElementById("ip-btn");
const result = document.getElementById("result");

button.addEventListener("click", async () => {
    result.textContent = "Loading...";

    try {
        const response = await fetch("/api/ip");
        const data = await response.json();

        if (data.ip) {
            result.textContent = `Your IP address is: ${data.ip}`;
        } else {
            result.textContent = "Error fetching IP.";
        }
    } catch (err) {
        result.textContent = "Something went wrong.";
    }
});