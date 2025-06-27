

document.addEventListener("DOMContentLoaded", function () {

    
    const dataTableOptions_Companies = {
        columnDefs: [
            { className: "centered", targets: [0, 1, 2, 3, 4, 5] },
            { orderable: false, targets: [0] },
            { searchable: true, targets: [0, 1] },
            { visible: true, targets: [6,7] },
            { responsivePriority: 1, targets: 0 },
            { responsivePriority: 2, targets: -1 },
            { width: '20%', targets: 4 },
        ],
        pageLength: 10,
        destroy: true,
        processing: true,
        responsive: true,
        autoWidth: false,
        iDisplayLength: 10,
        select: true,
        order: [[0, "desc"]],
        language: {
            "emptyTable": "No hay información",
            "info": "Mostrando _START_ a _END_ de _TOTAL_ Entradas",
            "infoEmpty": "Mostrando 0 a 0 de 0 Entradas",
            "infoFiltered": "(Filtrado de _MAX_ total entradas)",
            "lengthMenu": "Mostrar _MENU_ Entradas",
            "loadingRecords": "Cargando...",
            "processing": "Procesando...",
            "search": "Buscar:",
            "zeroRecords": "Sin resultados encontrados",
            "paginate": {
                "first": "Primero",
                "last": "Último",
                "next": "Siguiente",
                "previous": "Anterior"
            }
        },
        scrollY: '400px',  // altura fija para la tabla, scroll aparece si el contenido supera esa altura
        scrollCollapse: true, // si hay menos filas que la altura, colapsa el espacio
        initComplete: function () {
            console.log("✅ Tabla inicializada");
            const wrapper = document.getElementById("companies-table-wrapper");
            if (wrapper) {
                wrapper.style.opacity = 1;
                console.log("🎉 Opacity cambiado a 1");
            }
        }
    };

    const table = document.getElementById('datatable_Companies');
    if (table) {
        $('#datatable_Companies').DataTable(dataTableOptions_Companies);
    } else {
        console.warn("⚠️ No se encontró la tabla #datatable_Companies");
    }
});




/* colocar la fecha en imput date*/
window.onload = function(){
    var fecha = new Date(); //Fecha actu
    var mes = fecha.getMonth()+1; //obteniendo mes
    var dia = fecha.getDate(); //obteniendo dia
    var ano = fecha.getFullYear(); //obteniendo año
    if(dia<10)
      dia='0'+dia; //agrega cero si el menor de 10
    if(mes<10)
      mes='0'+mes //agrega cero si el menor de 10
    document.getElementById('txtDate').value=ano+"-"+mes+"-"+dia;
  }

  /*Calculate the tax when adding the base*/
$("#txtBase").on("input", function() {
    // Eliminar comas automáticamente mientras se escribe
    var base = $(this).val().replace(/,/g, '');  // Eliminar cualquier coma

    // Actualizar el valor del campo sin comas
    $(this).val(base);

    // Realizar el cálculo solo si el valor es un número válido
    var totalTaxcontrol = document.querySelector('#txtTotal');
    var baseValue = parseFloat(base);  // Convertir la base en número
    var tax = parseFloat(document.getElementById("txtTax").value);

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
$("#txtBase").on("keydown", function(event) {
    // Si la tecla presionada es la coma, evitar su ingreso
    if (event.key === ',' || event.keyCode === 188) {
        event.preventDefault();  // Impide que se ingrese la coma
    }
});


/* 
  $("#txtBase").change(function(){
    var totalTaxcontrol = document.querySelector('#txtTotal');
    var base =  parseFloat(document.getElementById("txtBase").value.replace(",","").replace(",","").replace(",",""));
    var tax =  parseFloat(document.getElementById("txtTax").value);
    totalTaxcontrol.value = (base * (tax/100)).toFixed(2).toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
}); 
 */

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
/*     if(condition == 'CM')
        $('#txtTax').val(tax/2);
    else */
    $('#txtTax').val(tax);
    document.querySelector('#txtReceipt').focus();
})

/*Get the value of a datatable*/
$('#tableBody_Companies').on( 'click', '#btn-modal-update', function () {
    var cuit = $(this).closest('tr').find('td:eq(0)').text();
    var company = $(this).closest('tr').find('td:eq(1)').text();
    var tax = $(this).closest('tr').find('td:eq(7)').text();
    var street = $(this).closest('tr').find('td:eq(2)').text();
    var number = $(this).closest('tr').find('td:eq(3)').text();
    var town = $(this).closest('tr').find('td:eq(4)').text();
    var state = $(this).closest('tr').find('td:eq(5)').text();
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
  document.querySelector('#modal-message').innerHTML = `Estas seguro que quiere eliminar al proveedor: ${cuit} ?`
  var url = './delete/'+`${cuit}`;
  $('#btn-delete').attr('href',url);
  $('#deleteCompany').modal('show');
})


/*Temporizador para alert*/
$('#alert').fadeIn();     
  setTimeout(function() {
       $("#alert").fadeOut();           
  },6000);

$("#txtAmount").on({
  "focus": function(event) {
      $(event.target).select();
  },
  "keyup": function(event) {
      $(event.target).val(function(index, value) {
      return value.toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
      });
  }
  });

$("#txtBase").on({
  "focus": function(event) {
      $(event.target).select();
  },
  "keyup": function(event) {
      $(event.target).val(function(index, value) {
      return value.toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
      });
  }
  });

  $("#txtReceipt").change(function(){
    var numberReceipt = document.querySelector('#txtReceipt');
    var number =  parseInt(document.getElementById("txtReceipt").value);
    numberReceipt.value = zfill(number,8);
}); 


function zfill(number, width) {
  var numberOutput = Math.abs(number); /* Valor absoluto del número */
  var length = number.toString().length; /* Largo del número */ 
  var zero = "0"; /* String de cero */  
  
  if (width <= length) {
      if (number < 0) {
            return ("-" + numberOutput.toString()); 
      } else {
            return numberOutput.toString(); 
      }
  } else {
      if (number < 0) {
          return ("-" + (zero.repeat(width - length)) + numberOutput.toString()); 
      } else {
          return ((zero.repeat(width - length)) + numberOutput.toString()); 
      }
  }
}
