let dataTable;
let dataTableIsInitialized = false;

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
    processing: true,
    // serverSide: true,
    deferRender: true,           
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
    }
};

const initDataTable = async() => {  
  if(dataTableIsInitialized){
    dataTable.destroy();
  }  
await list_business();
dataTable = $('#datatable_Business').DataTable(dataTableOptions);
dataTableIsInitialized = true;
};


const list_business = async() => {
  try{
    const response = await fetch('http://192.168.81.135:8084/business/data/');
    const data = await response.json();
    let content=``;
    data.business.forEach((business,index) => {
      content+=`
        <tr>
            <td class="td-item">${ business.cuit }</td>
            <td class="td-item">${ business.description }</td>
            <td class="td-item">${ business.street }</td>
            <td class="td-item">${ business.number }</td>
            <td class="td-item">${ business.town_id }</td>
            <td class="td-item">${ business.condition}</td>
            <td class="td-item">${ business.number }</td>
            <td class="td-item">${ business.tax }</td>
            <td class="td-item">${ business.condition }</td>
            <td class="td-item">${ business.date_updated }</td>
            <td class="btn-icon">
              <button id="btn-modal-create" type="button" class="btn btn-sm btn-outline-info" data-bs-toggle="modal"  data-bs-target="#createRetention"><i class="fa-solid fa-file-invoice-dollar"></i></button>
              <button id="btn-modal-update" type="button" class="btn btn-sm btn-outline-warning" data-bs-toggle="modal"  data-bs-target="#updateCompany"><i class="fa-solid fa-pencil"></i></button>
              <a id="btn-modal-delete" class='btn btn-sm btn-outline-danger' data-bs-toggle="modal" data-bs-target="#deleteCompany"><i class="fa-solid fa-trash"></i></a>
            </td>
        </tr>     
      `;
    });
    tableBody_Business.innerHTML = content;
  }catch (ex) {
    alert(ex);
  }
};

window.addEventListener('load', async () => {
  await initDataTable();
});


// /*Calculate the tax when adding the base*/
// $("#txtBase").change(function(){
//     var totalTaxcontrol = document.querySelector('#txtTotal');
//     var base =  parseFloat(document.getElementById("txtBase").value.replace(",","").replace(",","").replace(",",""));
//     var tax =  parseFloat(document.getElementById("txtTax").value);
//     totalTaxcontrol.value = (base * (tax/100)).toFixed(2).toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
// }); 

// /* colocar la fecha en imput date*/
// window.onload = function(){
//     var fecha = new Date(); //Fecha actu
//     var mes = fecha.getMonth()+1; //obteniendo mes
//     var dia = fecha.getDate(); //obteniendo dia
//     var ano = fecha.getFullYear(); //obteniendo año
//     if(dia<10)
//       dia='0'+dia; //agrega cero si el menor de 10
//     if(mes<10)
//       mes='0'+mes //agrega cero si el menor de 10
//     document.getElementById('txtDate').value=ano+"-"+mes+"-"+dia;
//   }


// /*Get the value of a datatable*/
// $('#tableBody_Companies').on( 'click', '#btn-modal-create', function () {
//     var cuit = $(this).closest('tr').find('td:eq(0)').text();
//     var business = $(this).closest('tr').find('td:eq(1)').text();
//     var tax = $(this).closest('tr').find('td:eq(7)').text();
//     var address = $(this).closest('tr').find('td:eq(2)').text();
//     var number = $(this).closest('tr').find('td:eq(3)').text();
//     var condition = $(this).closest('tr').find('td:eq(8)').text();
//     $('#txtCuit').val(cuit);
//     $('#txtCompany').val(business);
//     $('#txtAddress').val(address);
//     $('#txtNumber').val(number);
//     if(condition == 'CM')
//         $('#txtTax').val(tax/2);
//     else
//         $('#txtTax').val(tax);
//     document.querySelector('#txtReceipt').focus();
// })

// /*Get the value of a datatable*/
// $('#tableBody_Companies').on( 'click', '#btn-modal-update', function () {
//     var cuit = $(this).closest('tr').find('td:eq(0)').text();
//     var business = $(this).closest('tr').find('td:eq(1)').text();
//     var tax = $(this).closest('tr').find('td:eq(7)').text();
//     var street = $(this).closest('tr').find('td:eq(2)').text();
//     var number = $(this).closest('tr').find('td:eq(3)').text();
//     var town = $(this).closest('tr').find('td:eq(4)').text();
//     var condition = $(this).closest('tr').find('td:eq(8)').text();

//     $('#txtUpdateCuit').val(cuit);
//     $('#txtUpdateCompany').val(business);
//     $('#txtUpdateTax').val(tax);
//     $('#txtUpdateStreet').val(street)
//     $('#txtUpdateNumber').val(number);
//     $('#txtUpdateTown').val(town);
//     $('#txtUpdateCondition').val(condition);

//     var url = './update/'+`${cuit}`;
//     $('#form_business').attr('action',url);
//     $('#updateCompany').modal('show');
// })

// /*Get the value of a datatable for delete*/
// $('#tableBody_Companies').on( 'click', '#btn-modal-delete', function () {
//   var cuit= $(this).closest('tr').find('td:eq(0)').text();
//   document.querySelector('#modal-message').innerHTML = `Estas seguro que quiere eliminar al proveedor: ${cuit} ?`
//   var url = './delete/'+`${cuit}`;
//   $('#btn-delete').attr('href',url);
//   $('#deleteCompany').modal('show');
// })


// /*Temporizador para alert*/
// $('#alert').fadeIn();     
//   setTimeout(function() {
//        $("#alert").fadeOut();           
//   },6000);

// $("#txtAmount").on({
//   "focus": function(event) {
//       $(event.target).select();
//   },
//   "keyup": function(event) {
//       $(event.target).val(function(index, value) {
//       return value.toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
//       });
//   }
//   });

// $("#txtBase").on({
//   "focus": function(event) {
//       $(event.target).select();
//   },
//   "keyup": function(event) {
//       $(event.target).val(function(index, value) {
//       return value.toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
//       });
//   }
//   });

//   $("#txtReceipt").change(function(){
//     var numberReceipt = document.querySelector('#txtReceipt');
//     var number =  parseInt(document.getElementById("txtReceipt").value);
//     numberReceipt.value = zfill(number,8);
// }); 


// function zfill(number, width) {
//   var numberOutput = Math.abs(number); /* Valor absoluto del número */
//   var length = number.toString().length; /* Largo del número */ 
//   var zero = "0"; /* String de cero */  
  
//   if (width <= length) {
//       if (number < 0) {
//             return ("-" + numberOutput.toString()); 
//       } else {
//             return numberOutput.toString(); 
//       }
//   } else {
//       if (number < 0) {
//           return ("-" + (zero.repeat(width - length)) + numberOutput.toString()); 
//       } else {
//           return ((zero.repeat(width - length)) + numberOutput.toString()); 
//       }
//   }
// }

// $("#series").chained("#mark");


