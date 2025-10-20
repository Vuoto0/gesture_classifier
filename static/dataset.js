let label
let isRecording = false

function startRecording(gesture){
    document.getElementById("recDoneMsg").textContent = "Recording..."
    label = gesture
    isRecording = true
    setTimeout(() => {
        document.getElementById("recDoneMsg").textContent = "Done"
        isRecording = false
    }, 6000)
}

function sendData(blob){
    if(!isRecording)
        return 

    const dataToSend = new FormData()
    dataToSend.append("frame", blob, "frame.webp")
    dataToSend.append("label", label)

    fetch("/dataset/create_dataset", {
        method: "POST",
        body: dataToSend,
    })
    .then(responseObj => responseObj.blob())
    .then(blob => { frameImg.src = URL.createObjectURL(blob) })
}
