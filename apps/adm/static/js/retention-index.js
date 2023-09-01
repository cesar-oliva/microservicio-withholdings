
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
 $('#datatable-retentions').DataTable({dataTableOptions,
     "language": {
         "url": "//cdn.datatables.net/plug-ins/1.10.15/i18n/Spanish.json"
       }
 });
 

$('#alert').fadeIn();     
  setTimeout(function() {
       $("#alert").fadeOut();           
  },6000);