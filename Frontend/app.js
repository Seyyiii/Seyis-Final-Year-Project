async function uploadFile() {
    const fileInput = document.getElementById('fileInput');
    const resultDiv = document.getElementById('result');

    if (!fileInput.files.length) {
        alert("Please upload a file");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    resultDiv.innerHTML = "Analyzing...";

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        resultDiv.innerHTML = `\n            <p><strong>Status:</strong> ${data.prediction}</p>\n            <p><strong>Confidence:</strong> ${data.confidence}</p>\n        `;

    } catch (error) {
        resultDiv.innerHTML = "Error connecting to server";
    }
}