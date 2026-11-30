const counter = document.querySelector(".counter")
const breaks = document.querySelector(".breaks")
const timerMode = document.querySelector(".mode")
const startTimer = document.querySelector("input[type='button']")

let focusSeconds = 25 * 60
let breakSeconds = 5 * 60
let longBreakSeconds = 15 * 60
let numOfBreaks = 1

let totalSeconds = focusSeconds
let mode = "FOCUS"
let timer = null


startTimer.addEventListener("click", () => {
    if (timer !== null) { // if timer is currently runnning
        clearInterval(timer)
        timer = null
        startTimer.value = "RESUME"
    } else {
        timer = setInterval(updateTimer, 1000) // if timer hasn't started, this starts 25 min timer
        startTimer.value = "PAUSE"
    }
})

function switchToNextMode() {
    if (mode == "FOCUS") {
        if (numOfBreaks % 4 != 0) { // changes to short break
            timerMode.textContent = "Short break"
            mode = "BREAK"
            totalSeconds = breakSeconds
        } else { // changes to long break
            timerMode.textContent = "Long Break"
            mode = "BREAK"  
            totalSeconds = longBreakSeconds
        }
    } else {
        timerMode.textContent = "Focus"
        numOfBreaks++
        breaks.textContent = `#${numOfBreaks}`
        mode = "FOCUS"
        totalSeconds = focusSeconds
    }
    counter.textContent = formatTime(totalSeconds)
    startTimer.value = "START"
}


function formatTime(seconds) {
    let mins = Math.floor(seconds / 60)
    let secs = seconds % 60

    return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`
}

counter.textContent = formatTime(totalSeconds)

function updateTimer() {
    if (totalSeconds <= 0) {
        clearInterval(timer)
        timer = null
        switchToNextMode()
        return
    }

    totalSeconds--
    counter.textContent = formatTime(totalSeconds)
}

