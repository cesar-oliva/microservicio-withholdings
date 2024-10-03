const body = document.querySelector("body"),
    sidebar = body.querySelector(".sidebar"),
    toggle = body.querySelector(".toggle"),
    modeSwitch = body.querySelector(".toggle-switch"),
    modeText = body.querySelector(".mode-text");
    
    // loadDarkModeLocalStorage()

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

    // function loadDarkModeLocalStorage(){
    //     const darkModeSave = localStorage.getItem("darkMode")==="true"
    //     if(darkModeSave){
    //         body.classList.add("dark");
    //     }
    // }
