async function postData(url, data) {
    try {
        const response = await fetch(url, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });

        if (!response.ok) {
            throw new Error(`Server responded with ${response.status}`);
        }

        return await response.json();
    } catch (err) {
        console.error("Fetch error:", err);
        throw err;
    }
}

async function recommendCrop() {
    const resultBox = document.getElementById("cropResult");
    if (!resultBox) {
        console.error("cropResult element not found");
        return;
    }

    // Collect inputs
    const inputs = {
        nitrogen: document.getElementById("nitrogen")?.value,
        phosphorus: document.getElementById("phosphorus")?.value,
        potassium: document.getElementById("potassium")?.value,
        temperature: document.getElementById("temperature")?.value,
        humidity: document.getElementById("humidity")?.value,
        ph: document.getElementById("ph")?.value,
        rainfall: document.getElementById("rainfall")?.value
    };

    // Basic validation
    for (let key in inputs) {
        if (!inputs[key] || isNaN(inputs[key]) || inputs[key] === "") {
            resultBox.classList.remove("hidden");
            resultBox.innerHTML = `<p class="text-red-600">Please fill all fields with valid numbers.</p>`;
            return;
        }
    }

    resultBox.classList.remove("hidden");
    resultBox.innerHTML = `
        <div class="text-center py-6">
            <i class="fa-solid fa-spinner animate-spin text-4xl text-primary mb-4"></i>
            <p class="text-lg font-medium">Analyzing soil & climate data...</p>
        </div>
    `;

    try {
        console.log("Sending data:", inputs);

        const result = await postData("/api/recommend-crop", inputs);

        console.log("Response:", result);

        if (result.success) {
            resultBox.innerHTML = `
                <div class="bg-green-50 p-6 rounded-2xl border border-green-200">
                    <h3 class="text-2xl font-bold text-green-800 mb-4 flex items-center gap-3">
                        <i class="fa-solid fa-seedling text-3xl"></i>
                        Recommended Crop: ${result.crop_name}
                    </h3>
                    <p class="text-lg mb-2">
                        <strong>Confidence:</strong> 
                        <span class="font-bold text-green-700">${result.confidence * 100}%</span>
                    </p>
                    <p class="text-gray-700 mt-4">
                        This recommendation is based on your soil nutrients (N-P-K), temperature, humidity, pH and rainfall.
                    </p>
                </div>
            `;
        } else {
            resultBox.innerHTML = `
                <p class="text-red-600 text-center text-lg">
                    Error: ${result.error || "Could not get recommendation"}
                </p>
            `;
        }
    } catch (err) {
        console.error("Recommendation error:", err);
        resultBox.innerHTML = `
            <p class="text-red-600 text-center text-lg">
                Failed to connect to server. Please check if the application is running.
            </p>
        `;
    }
}