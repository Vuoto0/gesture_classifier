let label
let handedness
let isRecording = false

function startRecording(hand, gesture){
    document.getElementById("recDoneMsg").textContent = "Recording..."
    label = gesture
    handedness = hand
    console.log(gesture)
    isRecording = true
    setTimeout(() => {
        document.getElementById("recDoneMsg").textContent = "Done"
        isRecording = false
    }, 3000)
}

function sendData(blob){
    if(!isRecording)
        return 

    const dataToSend = new FormData()
    dataToSend.append("frame", blob, "frame.webp")
    dataToSend.append("handedness", handedness)
    dataToSend.append("label", label)

    fetch("/dataset/create_dataset", {
        method: "POST",
        body: dataToSend,
    })
    .then(responseObj => responseObj.blob())
    .then(blob => { frameImg.src = URL.createObjectURL(blob) })
}
