document.addEventListener("DOMContentLoaded", function () {

    const progress = document.querySelector(".progress-bar");

    if(progress){

        const width = progress.style.width;

        progress.style.width="0%";

        setTimeout(()=>{

            progress.style.width=width;

        },300);

    }

    const chartCanvas = document.getElementById("resumeChart");

    if(chartCanvas){

        new Chart(chartCanvas,{

            type:"bar",

            data:{

                labels:[
                    "ATS",
                    "Quality",
                    "Skills",
                    "Keywords"
                ],

                datasets:[{

                    label:"Resume Score",

                    data:[

                        Number(document.querySelectorAll(".analytics-card h2")[0].innerText.replace("%","")),

                        Number(document.querySelectorAll(".analytics-card h2")[1].innerText.replace("%","")),

                        Number(document.querySelectorAll(".analytics-card h2")[2].innerText.replace("%","")),

                        Number(document.querySelectorAll(".analytics-card h2")[3].innerText.replace("%",""))

                    ]

                }]

            },

            options:{

                responsive:true,

                plugins:{

                    legend:{

                        display:false

                    }

                },

                scales:{

                    y:{

                        beginAtZero:true,

                        max:100

                    }

                }

            }

        });

    }

});