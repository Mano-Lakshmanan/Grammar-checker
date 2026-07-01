const button = document.getElementById("checkBtn");

button.addEventListener("click", async () => {

    const text = document.getElementById("inputText").value;

    if(text.trim()===""){
        alert("Please enter some text.");
        return;
    }

    document.getElementById("loading").style.display="block";

    try{

        const response = await fetch("http://127.0.0.1:8000/grammar/check",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                text:text
            })

        });

        const data = await response.json();

        document.getElementById("correctedText").textContent =
        data.corrected_text;

        document.getElementById("grammarExplanation").textContent =
        data.grammar_explanation;

        document.getElementById("vocabularySuggestions").textContent =
        data.vocabulary_suggestions;

    }

    catch(error){

        alert("Unable to connect to backend.");

        console.log(error);

    }

    finally{

        document.getElementById("loading").style.display="none";

    }

});