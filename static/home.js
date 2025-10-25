const labels = ["up", "right", "down", "left", "open", "closed"]
const probabs = document.getElementById("probabs")

let game = new Snake(9)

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
            const prob = (obj.probabs[i] == undefined) ? "" : obj.probabs[i]
            nodes[i].textContent = labels[i] + ": " + prob
        }
        
        if(obj.gesture != "none"){
            game.unpause(obj.gesture)
            game.pause(obj.gesture)
            game.updateCurDirection(obj.gesture)
        
            if(game.ended && obj.gesture == "open"){
                document.getElementById("endMsg").textContent = ""
                document.getElementById("pauseMsg").textContent = "paused"
                document.getElementById("score").textContent = "score: 0"
                document.getElementById("grid").textContent = ""
            
                game = undefined
                game = new Snake(9)
            }
        }
    })
}