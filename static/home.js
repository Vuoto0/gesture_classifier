const labels = ["up", "right", "down", "left", "open", "closed"]
const probabs = document.getElementById("probabs")

let game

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

        if(game == undefined && obj.gesture == "open")
            game = new Snake(9)
        
        if(game != undefined && obj.gesture != "none"){
            game.pause(obj.gesture)
            game.unpause(obj.gesture)
            game.updateCurDirection(obj.gesture)
        
            if(game.ended && obj.gesture == "open"){
                document.getElementById("endMsg").textContent = ""
                document.getElementById("pauseMsg").textContent = ""
                document.getElementById("score").textContent = ""
                document.getElementById("gameArea").textContent = ""
            
                game = undefined
                game = new Snake(9)
            }
        }
    })
}