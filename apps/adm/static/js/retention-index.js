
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
 $('#datatable_retentions').DataTable({
    dataTableOptions,
    columnDefs: [{ width: '20%', targets: 4 }],
    columautoWidth: false,
    /*serverSide:true,*/
    processing: true,
    /*deferRender: true, */          
    iDisplayLength: 10,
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
      scrollY: '400px',  // altura fija para la tabla, scroll aparece si el contenido supera esa altura
      scrollCollapse: true, // si hay menos filas que la altura, colapsa el espacio
      initComplete: function() {
        document.getElementById("retention-table-wrapper").style.opacity = 1;
    }
 });
 
/*Get the value of a datatable for update*/
$('#tableBody_Retentions').on( 'click', '#btn-modal-update', function () {
    var number = $(this).closest('tr').find('td:eq(0)').text();
    var date = $(this).closest('tr').find('td:eq(1)').text();
    var cuit = $(this).closest('tr').find('td:eq(2)').text();
    var name= $(this).closest('tr').find('td:eq(3)').text();
    var tax = $(this).closest('tr').find('td:eq(4)').text();
    var receipt = $(this).closest('tr').find('td:eq(5)').text();
    var amount = $(this).closest('tr').find('td:eq(6)').text();
    var base = $(this).closest('tr').find('td:eq(7)').text();
    var total = $(this).closest('tr').find('td:eq(8)').text();

    $('#txtUpdateDate').val(date);
    $('#txtUpdateNumber').val(number);
    $('#txtUpdateCuit').val(cuit);
    $('#txtUpdateCompany').val(name);
    $('#txtUpdateTax').val(tax);
    $('#txtUpdateReceipt').val(receipt);
    $('#txtUpdateAmount').val(amount);
    $('#txtUpdateBase').val(base);
    $('#txtUpdateTotal').val(total);
    
    var url = './update/'+number
    $('#form_retention_update').attr('action',url);
    $('#updateRetention').modal('show');
})

/*Get the value of a datatable for delete*/
// Asegurarnos de que el valor ingresado en el campo de la base no tenga comas
$("#txtUpdateBase").on("input", function() {
    // Eliminar cualquier coma mientras se escribe
    var base = $(this).val().replace(/,/g, '');  // Eliminar cualquier coma

    // Actualizar el valor del campo sin comas
    $(this).val(base);

    // Realizar el cálculo solo si el valor es un número válido
    var totalTaxcontrol = document.querySelector('#txtUpdateTotal');
    var baseValue = parseFloat(base);  // Convertir la base en número
    var tax = parseFloat(document.getElementById("txtUpdateTax").value);

    // Verificar si la base es un número válido
    if (isNaN(baseValue)) {
        totalTaxcontrol.value = "";  // Si no es un número, no se realiza el cálculo
        return;
    }

    // Verificar si el impuesto es un número válido
    if (isNaN(tax)) {
        totalTaxcontrol.value = "";  // Si el impuesto no es válido, no se realiza el cálculo
        return;
    }

    // Calcular el impuesto
    var totalTax = baseValue * (tax / 100);

    // Mostrar el resultado con dos decimales y agregar comas para miles
    totalTaxcontrol.value = totalTax.toFixed(2).toString().replace(/(\d)(?=(\d{3})+\b)/g, "$1,");
});

// Prevenir que el usuario ingrese la coma directamente
$("#txtUpdateBase").on("keydown", function(event) {
    // Si la tecla presionada es la coma, evitar su ingreso
    if (event.key === ',' || event.keyCode === 188) {
        event.preventDefault();  // Impide que se ingrese la coma
    }
});

/* 
$("#txtUpdateBase").change(function(){
    var totalTaxcontrol = document.querySelector('#txtUpdateTotal');
    var base =  parseFloat(document.getElementById("txtUpdateBase").value.replace(",","").replace(",","").replace(",",""));
    var tax =  parseFloat(document.getElementById("txtUpdateTax").value);
    totalTaxcontrol.value = (base * (tax/100)).toFixed(2).toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
}); */ 

/* $("#txtUpdateBase").on("input", function() {
    var totalTaxcontrol = document.querySelector('#txtUpdateTotal');
    var base = parseFloat(document.getElementById("txtUpdateBase").value.replace(/,/g, ""));
    if (isNaN(base)) {
        totalTaxcontrol.value = ""; // Si no es un número, no se realiza el cálculo
        return;
    }
    var tax = parseFloat(document.getElementById("txtUpdateTax").value);
    if (isNaN(tax)) {
        totalTaxcontrol.value = ""; // Si el impuesto no es válido, no se realiza el cálculo
        return;
    }
    var totalTax = base * (tax / 100);
    totalTaxcontrol.value = totalTax.toFixed(2).toString().replace(/(\d)(?=(\d{3})+\b)/g, "$1,");
}); */

$('#alert').fadeIn();     
  setTimeout(function() {
       $("#alert").fadeOut();           
  },6000);

$("#txtUpdateAmount").on({
"focus": function(event) {
    $(event.target).select();
},
"keyup": function(event) {
    $(event.target).val(function(index, value) {
    return value.toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
    });
}
});

$("#txtUpdateBase").on({
"focus": function(event) {
    $(event.target).select();
},
"keyup": function(event) {
    $(event.target).val(function(index, value) {
    return value.toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
    });
}
});