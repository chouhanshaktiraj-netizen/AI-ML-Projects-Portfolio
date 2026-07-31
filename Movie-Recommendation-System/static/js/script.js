const input = document.getElementById("movieInput");
const suggestions = document.getElementById("suggestions");
const recommendBtn = document.getElementById("recommendBtn");
const loader = document.getElementById("loader");
const container = document.getElementById("movieContainer");

// -----------------------------
// Autocomplete
// -----------------------------

input.addEventListener("keyup", async () => {

    const query = input.value.trim();

    if(query.length < 2){

        suggestions.innerHTML = "";

        return;

    }

    try{

        const response = await fetch(`/movies?q=${query}`);

        const movies = await response.json();

        suggestions.innerHTML = "";

        movies.forEach(movie=>{

            const div = document.createElement("div");

            div.textContent = movie;

            div.onclick=()=>{

                input.value = movie;

                suggestions.innerHTML="";

            }

            suggestions.appendChild(div);

        });

    }

    catch(err){

        console.log(err);

    }

});

// -----------------------------
// Recommend
// -----------------------------

recommendBtn.addEventListener("click",loadRecommendations);

input.addEventListener("keypress",function(e){

    if(e.key==="Enter"){

        loadRecommendations();

    }

});

async function loadRecommendations(){

    const movie=input.value.trim();

    if(movie===""){

        alert("Enter a movie name.");

        return;

    }

    loader.style.display="flex";

    container.innerHTML="";

    const form=new FormData();

    form.append("movie",movie);

    try{

        const response=await fetch("/recommend",{

            method:"POST",

            body:form

        });

        const data=await response.json();

        loader.style.display="none";

        if(data.status==="error"){

            alert(data.message);

            return;

        }

        renderMovies(data.movies);

    }

    catch(err){

        loader.style.display="none";

        alert("Something went wrong.");

        console.log(err);

    }

}

// -----------------------------
// Render Cards
// -----------------------------

function renderMovies(movies){

    container.innerHTML="";

    movies.forEach(movie=>{

        container.innerHTML += `

        <div class="movie-card">

            <img src="${movie.poster}" alt="${movie.title}">

            <div class="movie-info">

                <h3>${movie.title}</h3>

                <p>⭐ ${movie.rating}</p>

                <p>${movie.genres}</p>

                <button onclick='showDetails(${JSON.stringify(movie)})'>
                    View Details
                </button>

            </div>

        </div>

        `;

    });

}
// -----------------------------
// Placeholder
// -----------------------------

function showDetails(movie){

    document.getElementById("movieModal").style.display = "flex";

    document.getElementById("modalPoster").src = movie.poster;

    document.getElementById("modalTitle").innerText = movie.title;

    document.getElementById("modalRating").innerText = movie.rating;

    document.getElementById("modalGenres").innerText = movie.genres;

    document.getElementById("modalRelease").innerText = movie.release_date;

    document.getElementById("modalRuntime").innerText = movie.runtime + " min";

    document.getElementById("modalOverview").innerText = movie.overview;

    const trailerBtn = document.getElementById("trailerBtn");

    if(movie.trailer){

        trailerBtn.style.display = "inline-block";

        trailerBtn.onclick = function(){

            window.open(movie.trailer, "_blank");

        };

    }else{

        trailerBtn.style.display = "none";

    }

}