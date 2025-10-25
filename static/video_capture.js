//image element to display received video
let frameImg = new Image()
frameImg.addEventListener("load", () => {
    recvContext.drawImage(frameImg, -recvCanvas.width, 0, recvCanvas.width, recvCanvas.height)
})

const constraints = {
    audio: false,
    video: { width: 1280, height: 720, framerate: {ideal: 60}},
};

const idealSamplePeriod = 1000 / constraints.video.framerate.ideal
const idealHandDetectionPeriod = idealSamplePeriod * 3
const sendCanvas = document.createElement("canvas")
const recvCanvas = document.getElementById("recvCanvas")
let sendContext
let recvContext

//get video stream
navigator.mediaDevices
.getUserMedia(constraints)
.then((stream) => {
    //output original video
    const video = document.createElement("video")
//    const video = document.getElementById("originalVideo")
//    video.style = "transform: scaleX(-1)"
    video.width = constraints.video.width / 3
    video.height = constraints.video.height / 3
    
    //setup canvas to send frames from 
    sendCanvas.width = video.width
    sendCanvas.height = video.height
    sendContext = sendCanvas.getContext("2d")

    //setup canvas to receive frames to
    recvCanvas.width = video.width
    recvCanvas.height = video.height
    recvContext = recvCanvas.getContext("2d")
    recvContext.scale(-1, 1)

    //play original video, draw on send canvas and send frames to server
    video.srcObject = stream;
    video.onloadedmetadata = () => {
        video.play();
        setInterval(() => {
            sendContext.drawImage(video, 0, 0, sendCanvas.width, sendCanvas.height)
            sendCanvas.toBlob(frameBlob => sendData(frameBlob) , "image/webp")
        }, idealHandDetectionPeriod)
    }
})
.catch((err) => {
    console.log(err)
    if(err.name = "NotAllowedError" || err.name == "NotFoundError")
    document.getElementById("errorMsg").textContent = "Ricaricare la pagina e consentire l'utilizzo della videocamera"
});
