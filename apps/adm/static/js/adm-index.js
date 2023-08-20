
/* parametros de la datatable*/
const dataTableOptions = {
    columnDefs: [
        {className: "centered", targets: [0,1,2,3,4,5]},
        {orderable: false, targets: [0]},
        {searchable: false, targets: [0,1]},
    ],
    pageLength: 20,
    destroy: true,
};

/*inicializacion de la datatable*/
$('#datatable-retentions').DataTable({dataTableOptions});

/* colocar la fecha en imput date*/
var dateControl = document.querySelector('#txtDate');
fecha = new Date();
dateControl.value = fecha.getFullYear() + "-" + ("0" + (fecha.getMonth() + 1)).slice(-2) + "-" + fecha.getDate();

/*Obtener el valor de una datatable a imput*/
// agrega un listener del evento on('click') para capturar cuando se presiona un botón
$('#tableBody_Retentions').on( 'click', '#btn-select', function () {
    // cuando eso suceda, captura el valor de la primer columna, y asígnalo al input donde quieres mostrarlo
    var cuit = $(this).closest('tr').find('td:eq(0)').text();
    var company = $(this).closest('tr').find('td:eq(1)').text();
    var tax = $(this).closest('tr').find('td:eq(2)').text();
    $('#txtCuit').val(cuit);
    $('#txtCompany').val(company);
    $('#txtTax').val(tax);
} );


function getNumber(){
    $('#tableBody_Retentions').on( 'click', '#btn-select', function () {
        // cuando eso suceda, captura el valor de la primer columna, y asígnalo al input donde quieres mostrarlo
        var number = $(this).closest('tr').find('td:eq(1)').text();
        return parseInt(number);
    } );
}

$("#txtBase").change(function(){
    var totalTaxontrol = document.querySelector('#txtTotal');
    var base =  parseFloat(document.getElementById("txtBase").value);
    var tax =  parseFloat(document.getElementById("txtTax").value);
    totalTaxontrol.value = base * (tax/100);
    console.log(base);
    
}); 

function openUrl(url){
 console.log(url)
}
