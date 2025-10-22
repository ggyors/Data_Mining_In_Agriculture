//Manipulation de la barre de navigation
const nav = document.querySelector("nav"); // pas de # à mettre car il n'y a qu'un seul nav

window.addEventListener("scroll", () => {
    console.log(window.scrollY);
    if (window.scrollY > 50) {
        nav.style.top = 0;
    } else {
        nav.style.top = "-70px";
    }
});

//Manipulation de la barre de progression
const progress = document.querySelector("progress");

console.log(progress);

//Manipulation du form de sélection de culture

const select = document.querySelector("select")

select.addEventListener("se", (e)=>{
    e.preventDefault();
})


//Création du tableau des valeurs du CSV
Papa.parse("./excel_cluster.csv",{download : true, header:  false, // mettre le header à true permet de faire pour chaque ligne un dictionnaire ou l'on a comme clé le header de la colonne et comme valeur la valeur de la ligne.
    complete: function(results){
        let i = 1;
        results.data.map((data,index)=>{ // data = ligne

            if(i === 0){ //c'est la première fois que l'on passe dans la ligne
                let table = document.getElementById("tbl-data");
                generateTableHead(table,data);
            }else{
                let table = document.getElementById("tbl-data");
                generateTableRows(table,data);
            }
            i++;
        })
    }
});

function generateTableHead(table, data){
    let thead = table.createTHead();
    let row = thead.insertRow();
    for(let key of data){
        let th = document.createElement('th');
        let text = document.createTextNode(key);
        th.appendChild(text); //chaque tablehead créée possède le texte de la ligne
        row.appendChild(th); // chaque ligne possède comme fils la table head
    }
}

function generateTableRows(table,data){ // créée toute une ligne d'éléments bloqués dans des tablehead
    let newRow = table.insertRow(-1);
    data.map((row,index)=>{
        let newCell = newRow.insertCell();
        let newText = document.createTextNode(row);
        newCell.appendChild(newText);
    })
}

//---------------------------

//Ajout de chaque plantation

Papa.parse("./excel_cluster.csv",{download : true, header:  false,
    complete: function(results){
        results.data.map((data,index) => {
            const optionId = data[0];
            const optionText = data[0];
            const existingOption = document.querySelector(`select option[value="${optionId}"]`);
            if(!existingOption){
                document.querySelector("form > select").innerHTML +=
                    `<option value="${optionId}">${optionText}</option>`;
            }
        });
    }
});