const labels = ["up", "right", "down", "left", "open", "closed"]
const probabs = document.getElementById("probabs")

function sendData(data){
    fetch("/request", {
        method: "POST",
        body: data,
    })
    .then(responseObj => responseObj.text())
    .then(textObj => {
        obj = JSON.parse(textObj)
        const frame = new Blob([Uint8Array.fromBase64(obj.frame)], {type: "image/webp"})
        frameImg.src = URL.createObjectURL(frame)
        document.getElementById("gesture").textContent = obj.gesture

        for(let i = 0; i < 6; i++){
            nodes = probabs.children
            nodes[i].textContent = labels[i] + ": " + obj.probabs[i]
        }
    })
}
