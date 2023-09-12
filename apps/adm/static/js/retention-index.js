
/*Datatable parameters*/
const dataTableOptions = {
     columnDefs: [
         {className: "centered", targets: [0,1,2,3,4,5]},
         {orderable: false, targets: [0]},
         {searchable: false, targets: [0,1]},
     ],
     pageLength: 10,
     destroy: true,
     order: [[0,"asc"]]
 };
 
 /*Datatable initialization*/
 $('#datatable-retentions').DataTable({dataTableOptions,
     "language": {
         "url": "//cdn.datatables.net/plug-ins/1.10.15/i18n/Spanish.json"
       }
 });
 
/*Get the value of a datatable*/
$('#tableBody_Retentions').on( 'click', '#btn-modal-update', function () {
    var number = $(this).closest('tr').find('td:eq(0)').text();
    var date = $(this).closest('tr').find('td:eq(1)').text();
    var cuit = $(this).closest('tr').find('td:eq(2)').text();
    var name= $(this).closest('tr').find('td:eq(3)').text();
    var address = $(this).closest('tr').find('td:eq(4)').text();
    var tax = $(this).closest('tr').find('td:eq(5)').text();
    var receipt = $(this).closest('tr').find('td:eq(6)').text();
    var amount = $(this).closest('tr').find('td:eq(7)').text();
    var base = $(this).closest('tr').find('td:eq(8)').text();
    var total = $(this).closest('tr').find('td:eq(9)').text();

    $('#txtUpdateDate').val(date);
    $('#txtUpdateNumber').val(number);
    $('#txtUpdateCuit').val(cuit);
    $('#txtUpdateCompany').val(name);
    $('#txtUpdateAddress').val(address);
    $('#txtUpdateTax').val(tax);
    $('#txtUpdateReceipt').val(receipt);
    $('#txtUpdateAmount').val(amount);
    $('#txtUpdateBase').val(base);
    $('#txtUpdateTotal').val(total);

})

$ ('close').click();$('#exampleModal.close');

$('#alert').fadeIn();     
  setTimeout(function() {
       $("#alert").fadeOut();           
  },6000);
