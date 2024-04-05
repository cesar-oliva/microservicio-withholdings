
/*Datatable parameters*/
const dataTableOptions = {
    columnDefs: [
        {className: "centered", targets: [0,1,2,3,4,5]},
        {orderable: false, targets: [0]},
        {searchable: false, targets: [0,1]},
        {visible: false, targets: [2]},
    ],
    pageLength: 10,
    destroy: true,
};

/*Datatable initialization*/
$('#datatable_Companies').DataTable({
    dataTableOptions,
    select: true,
    responsive: true,
    columnDefs: [
      { responsivePriority: 1, targets: 0 },
      { responsivePriority: 2, targets: -1 }
    ],
    order: [[0,"desc"]],
    language: {
      "decimal": "",
      "emptyTable": "No hay información",
      "info": "Mostrando _START_ a _END_ de _TOTAL_ Entradas",
      "infoEmpty": "Mostrando 0 to 0 of 0 Entradas",
      "infoFiltered": "(Filtrado de _MAX_ total entradas)",
      "infoPostFix": "",
      "thousands": ",",
      "lengthMenu": "Mostrar _MENU_ Entradas",
      "loadingRecords": "Cargando...",
      "processing": "Procesando...",
      "search": "Buscar:",
      "zeroRecords": "Sin resultados encontrados",
      "paginate": {
          "first": "Primero",
          "last": "Ultimo",
          "next": "Siguiente",
          "previous": "Anterior"
      }
    },
});

/*var dt = $('#datatable-Companies').DataTable()
  dt.columns([2,3,4,5,6]).visible(false);*/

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
$('#tableBody_Companies').on( 'click', '#btn-modal-create', function () {
    var cuit = $(this).closest('tr').find('td:eq(0)').text();
    var company = $(this).closest('tr').find('td:eq(1)').text();
    var tax = $(this).closest('tr').find('td:eq(7)').text();
    var address = $(this).closest('tr').find('td:eq(2)').text();
    var number = $(this).closest('tr').find('td:eq(3)').text();
    var condition = $(this).closest('tr').find('td:eq(8)').text();
    $('#txtCuit').val(cuit);
    $('#txtCompany').val(company);
    $('#txtAddress').val(address);
    $('#txtNumber').val(number);
    if(condition == 'CM')
        $('#txtTax').val(tax/2);
    else
        $('#txtTax').val(tax);
})

/*Get the value of a datatable*/
$('#tableBody_Companies').on( 'click', '#btn-modal-update', function () {
    var cuit = $(this).closest('tr').find('td:eq(0)').text();
    var company = $(this).closest('tr').find('td:eq(1)').text();
    var tax = $(this).closest('tr').find('td:eq(7)').text();
    var street = $(this).closest('tr').find('td:eq(2)').text();
    var number = $(this).closest('tr').find('td:eq(3)').text();
    var state = $(this).closest('tr').find('td:eq(4)').text();
    var town = $(this).closest('tr').find('td:eq(5)').text();
    var zip = $(this).closest('tr').find('td:eq(6)').text();
    var condition = $(this).closest('tr').find('td:eq(8)').text();

    $('#txtUpdateCuit').val(cuit);
    $('#txtUpdateCompany').val(company);
    $('#txtUpdateTax').val(tax);
    $('#txtUpdateStreet').val(street)
    $('#txtUpdateNumber').val(number);
    $('#txtUpdateState').val(state);
    $('#txtUpdateTown').val(town);
    $('#txtUpdateZip').val(zip);
    $('#txtUpdateCondition').val(condition);

    var url = './update/'+`${cuit}`;
    $('#form_company').attr('action',url);
    $('#updateCompany').modal('show');
})

/*Get the value of a datatable for delete*/
$('#tableBody_Companies').on( 'click', '#btn-modal-delete', function () {
  var cuit= $(this).closest('tr').find('td:eq(0)').text();
  console.log(cuit)
  var url = './delete/'+`${cuit}`;
  $('#btn-delete').attr('href',url);
  $('#deleteCompany').modal('show');
})


/*Temporizador para alert*/
$('#alert').fadeIn();     
  setTimeout(function() {
       $("#alert").fadeOut();           
  },6000);


