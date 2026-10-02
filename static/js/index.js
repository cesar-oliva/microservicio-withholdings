const body = document.querySelector("body"),
    sidebar = body.querySelector(".sidebar"),
    toggle = body.querySelector(".toggle"),
    modeSwitch = body.querySelector(".toggle-switch"),
    modeText = body.querySelector(".mode-text");

if (!sidebar || !toggle || !modeSwitch || !modeText) {
    // The shared script is also loaded by pages without the application shell.
    // Those pages do not have theme or sidebar controls to initialize.
} else {
        modeText.innerText = body.classList.contains("dark") ? "Light Mode" : "Dark Mode";

    toggle.addEventListener("click", () =>{
        sidebar.classList.toggle("close");
    });

    modeSwitch.addEventListener("click", () =>{
        body.classList.toggle("dark");

        if(body.classList.contains("dark")){
            modeText.innerText = "Light Mode"
            localStorage.setItem("darkMode", "true")
        }else{
            modeText.innerText = "Dark Mode"
            localStorage.setItem("darkMode", "false")
        }

    });
}
