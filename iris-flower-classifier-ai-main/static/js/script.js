// =============================================
// Iris Flower Classifier
// =============================================

async function predictFlower() {

    const sl = document.getElementById("sl").value;
    const sw = document.getElementById("sw").value;
    const pl = document.getElementById("pl").value;
    const pw = document.getElementById("pw").value;

    if (!sl || !sw || !pl || !pw) {
        alert("Please fill all input fields.");
        return;
    }

    const loader = document.getElementById("loader");
    loader.style.display = "block";

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                sepal_length: sl,
                sepal_width: sw,
                petal_length: pl,
                petal_width: pw

            })

        });

        const data = await response.json();

        loader.style.display = "none";

        if (!data.success) {

            alert(data.error);

            return;

        }

        // ===============================
        // Prediction Text
        // ===============================

        document.getElementById("prediction").innerHTML =
            "Prediction : " + data.class;

        document.getElementById("confidence").innerHTML =
            "Confidence : " + data.confidence + "%";

        // ===============================
        // Confidence Bar
        // ===============================

        document.getElementById("confidenceBar").style.width =
            data.confidence + "%";

        // ===============================
        // Probability Bars
        // ===============================

        document.getElementById("setosaBar").style.width =
            data.probabilities.setosa + "%";

        document.getElementById("versicolorBar").style.width =
            data.probabilities.versicolor + "%";

        document.getElementById("virginicaBar").style.width =
            data.probabilities.virginica + "%";

        // ===============================
        // Change Flower Image
        // ===============================

        let image = document.getElementById("flowerImage");

        if (data.class === "setosa") {

            image.src = "/static/images/setosa.jpg";

        }

        else if (data.class === "versicolor") {

            image.src = "/static/images/versicolor.jpg";

        }

        else {

            image.src = "/static/images/virginica.jpg";

        }

        // ===============================
        // Result Animation
        // ===============================

        const card = document.querySelector(".result-card");

        card.classList.remove("show");

        void card.offsetWidth;

        card.classList.add("show");

    }

    catch (error) {

        loader.style.display = "none";

        alert("Something went wrong.");

        console.error(error);

    }

}


// =============================================
// Smooth Scroll Reveal Animation
// =============================================

const observer = new IntersectionObserver(entries => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {

            entry.target.classList.add("show");

        }

    });

});

document.querySelectorAll("section").forEach(section => {

    observer.observe(section);

});


// =============================================
// Navbar Shadow
// =============================================

window.addEventListener("scroll", () => {

    const nav = document.querySelector("nav");

    if (window.scrollY > 60) {

        nav.classList.add("scrolled");

    }

    else {

        nav.classList.remove("scrolled");

    }

});