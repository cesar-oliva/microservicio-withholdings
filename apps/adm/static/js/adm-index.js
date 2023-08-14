
/* parametros de la datatable*/
const dataTableOptions = {
    columnDefs: [
        {className: "centered", targets: [0,1,2,3,4,5,6,7,8]},
        {orderable: false, targets: [7,8]},
        {searchable: false, targets: [0,3]}
    ],
    pageLength: 20,
    destroy: true
};

/*inicializacion de la datatable*/
$('#datatable-retentions').DataTable({dataTableOptions});

/* colocar la fecha en imput date*/
var dateControl = document.querySelector('#txtDate');
fecha = new Date();
dateControl.value = fecha.getFullYear() + "-" + ("0" + (fecha.getMonth() + 1)).slice(-2) + "-" + fecha.getDate();

/*Obtener el valor de una datatable a imput*/
const table = document.getElementById('tableBody_Retentions');
const form = document.getElementById('form_retention');
const cuit = document.querySelector('#txtCuit');
const company = document.querySelector('#txtCompany');
const tax= document.querySelector('#txtTax');
let count = 0;

table.addEventListener('click',(e) =>{
    e.stopPropagation();
    let data = e.target.parentElement.parentElement.children;
    fillData(data)
})

const fillData = (data) => {
    cuit.value = data[2].textContent;
    company.value = data[3].textContent;
    tax.value = data[6].textContent;
}