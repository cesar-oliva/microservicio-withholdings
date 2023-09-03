
/*Datatable parameters*/
const dataTableOptions = {
    columnDefs: [
        {className: "centered", targets: [0,1,2,3,4,5]},
        {orderable: false, targets: [0]},
        {searchable: false, targets: [0,1]},
    ],
    pageLength: 10,
    destroy: true,
};

/*Datatable initialization*/
$('#datatable-Reports').DataTable({
    "serverSide":true,
    "processing":true,
    dataTableOptions,
    "language": {
        "url": "//cdn.datatables.net/plug-ins/1.10.15/i18n/Spanish.json"
      }
});


/*Place the date on imput date*/
var dateControl = document.querySelector('#txtDate');
fecha = new Date();
dateControl.value = fecha.getFullYear() + "-" + ("0" + (fecha.getMonth() + 1)).slice(-2) + "-" + fecha.getDate();

/*Calculate the tax when adding the base*/
$("#txtBase").change(function(){
    var totalTaxontrol = document.querySelector('#txtTotal');
    var base =  parseFloat(document.getElementById("txtBase").value);
    var tax =  parseFloat(document.getElementById("txtTax").value);
    totalTaxontrol.value = base * (tax/100);
}); 

/* colocar la fecha en imput date*/
window.onload = function(){
    var fecha = new Date(); //Fecha actual
    var mes = fecha.getMonth()+1; //obteniendo mes
    var dia = fecha.getDate(); //obteniendo dia
    var ano = fecha.getFullYear(); //obteniendo año
    if(dia<10)
      dia='0'+dia; //agrega cero si el menor de 10
    if(mes<10)
      mes='0'+mes //agrega cero si el menor de 10
    document.getElementById('txtDate').value=ano+"-"+mes+"-"+dia;
  }


/*Get the value of a datatable*/
$('#tableBody_Reports').on( 'click', '#btn-modal-create', function () {
    var cuit = $(this).closest('tr').find('td:eq(0)').text();
    var company = $(this).closest('tr').find('td:eq(1)').text();
    var tax = $(this).closest('tr').find('td:eq(3)').text();
    var address = $(this).closest('tr').find('td:eq(2)').text();
    var condition = $(this).closest('tr').find('td:eq(6)').text();
    $('#txtCuit').val(cuit);
    $('#txtCompany').val(company);
    $('#txtAddress').val(address);
    if(condition == 'CM')
        $('#txtTax').val(tax/2);
    else
        $('#txtTax').val(tax);
})

/*Get the value of a datatable*/
$('#tableBody_Reports').on( 'click', '#btn-modal-update', function () {
    var cuit = $(this).closest('tr').find('td:eq(0)').text();
    var company = $(this).closest('tr').find('td:eq(1)').text();
    var tax = $(this).closest('tr').find('td:eq(3)').text();
    var address = $(this).closest('tr').find('td:eq(2)').text();
    var condition = $(this).closest('tr').find('td:eq(4)').text();
    $('#txtUpdateCuit').val(cuit);
    $('#txtUpdateCompany').val(company);
    $('#txtUpdateTax').val(tax);
    $('#txtUpdateAddress').val(address);
    $('#txtUpdateCondition').val(condition);
    console.log(typeof(end));
})


$ ('close').click();$('#exampleModal.close');

/*Temporizador para alert*/
$('#alert').fadeIn();     
  setTimeout(function() {
       $("#alert").fadeOut();           
  },6000);


