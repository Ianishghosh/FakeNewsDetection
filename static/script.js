document.getElementById("predictBtn").addEventListener("click", () => {
    const newsText = document.getElementById("newsInput").value;

    if(!newsText.trim()){
        const resultElem = document.getElementById("result");
        resultElem.innerText = "Please enter some text!";
        resultElem.style.color = "orange";
        return;
    }

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: newsText })
    })
    .then(response => response.json())
    .then(data => {
        const resultElem = document.getElementById("result");
        if(data.error){
            resultElem.innerText = data.error;
            resultElem.style.color = "orange";
        } else {
            resultElem.innerText = `${data.result} (${data.confidence}%)`;
            resultElem.style.color = data.color;
        }
    })
    .catch(error => console.error("Error:", error));
});
