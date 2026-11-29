const counter = document.querySelector(".counter")
const startTimer = document.querySelector("input[type='button']")

val = counter.textContent
let timerOnScreen = val.toFixed(2) // storing 25.00
timerOnScreen = String(timerOnScreen) // store "25.00"
listedTimer = timerOnScreen.split(".") // stores ["25", "00"]

let timer = null

startTimer.addEventListener("click", () => {
    if (timer !== null) { // if timer is currently runnning
        clearInterval(timer)
        timer = null
        startTimer.value = "RESUME"
    } else {
        timer = setInterval(updateTimer, 1500000) // if timer hasn't started, this starts 25 min timer
        startTimer.value = "PAUSE"
    }
})

function updateTimer() {
    if (listedTimer[0] != "00" && listedTimer[1] != "00") {
        if (listedTimer[-1] == "00") {
            let min = Number(listedTimer[0])
            listedTimer[0] == String(min - 1)
            listedTimer[1] = "59"
            counter.textContent = `${listedTimer[0]}:${listedTimer[1]}`
        } else {
            let sec = Number(listedTimer[1])
            listedTimer[1] = String(sec - 1)
            counter.textContent = `${listedTimer[0]}:${listedTimer[1]}`
        }
    } else {
        clearInterval(timer)
        timer = null
        console.log("Timer is finished")
    }
}

