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
await list_retentions();
dataTable = $('#datatable_retentions').DataTable(dataTableOptions);
dataTableIsInitialized = true;
};


const list_retentions = async() => {
  try{
    const response = await fetch('http://192.168.81.135:8084/retentions/data/');
    const data = await response.json();
    let content=``;
    data.retentions.forEach((retention,index) => {
      content+=`
        <tr>
            <td class="td-item">${ retention.number }</td>
            <td class="td-item">${ retention.date }</td>
            <td class="td-item">${ retention.cuit_id }</td>
            <td class="td-item">${ retention.cuit}</td>
            <td class="td-item">${ retention.tax}</td>
            <td class="td-item">${ retention.number_receipt}</td>
            <td class="td-item">${ retention.amount}</td>
            <td class="td-item">${ retention.base_calculation}</td>
            <td class="td-item">${ retention.total_tax}</td>
            <td class="btn-icon">
                <a href="{% url 'retention_pdf' number=item.number  %}" target="_blank" class='btn btn-sm btn-outline-info'><i class="fa-solid fa-file-pdf"></i></a>
                <button id="btn-modal-update" type="button" class="btn btn-sm btn-outline-warning" data-bs-toggle="modal"  data-bs-target="#updateRetention"><i class="fa-solid fa-pencil"></i></button>
                <a id="btn-modal-delete" class='btn btn-sm btn-outline-danger' data-bs-toggle="modal" data-bs-target="#deleteRetention"><i class="fa-solid fa-trash"></i></a>
            </td>
        </tr>     
      `;
    });
    tableBody_Retentions.innerHTML = content;
  }catch (ex) {
    alert(ex);
  }
};

window.addEventListener('load', async () => {
  await initDataTable();
});

 
// /*Get the value of a datatable for update*/
// $('#tableBody_Retentions').on( 'click', '#btn-modal-update', function () {
//     var number = $(this).closest('tr').find('td:eq(0)').text();
//     var date = $(this).closest('tr').find('td:eq(1)').text();
//     var cuit = $(this).closest('tr').find('td:eq(2)').text();
//     var name= $(this).closest('tr').find('td:eq(3)').text();
//     var tax = $(this).closest('tr').find('td:eq(4)').text();
//     var receipt = $(this).closest('tr').find('td:eq(5)').text();
//     var amount = $(this).closest('tr').find('td:eq(6)').text();
//     var base = $(this).closest('tr').find('td:eq(7)').text();
//     var total = $(this).closest('tr').find('td:eq(8)').text();

//     $('#txtUpdateDate').val(date);
//     $('#txtUpdateNumber').val(number);
//     $('#txtUpdateCuit').val(cuit);
//     $('#txtUpdateCompany').val(name);
//     $('#txtUpdateTax').val(tax);
//     $('#txtUpdateReceipt').val(receipt);
//     $('#txtUpdateAmount').val(amount);
//     $('#txtUpdateBase').val(base);
//     $('#txtUpdateTotal').val(total);
    
//     var url = './update/'+number
//     $('#form_retention_update').attr('action',url);
//     $('#updateRetention').modal('show');
// })

// /*Get the value of a datatable for delete*/
// $('#tableBody_Retentions').on( 'click', '#btn-modal-delete', function () {
//     var number = $(this).closest('tr').find('td:eq(0)').text();
//     document.querySelector('#modal-message').innerHTML = `Estas seguro que quiere eliminar la retencion: ${number} ?`
//     var url = './delete/'+number
//     $('#btn-delete').attr('href',url);
//     $('#deleteRetention').modal('show');
// })

// /*Calculate the tax when adding the base*/
// $("#txtUpdateBase").change(function(){
//     var totalTaxcontrol = document.querySelector('#txtUpdateTotal');
//     var base =  parseFloat(document.getElementById("txtUpdateBase").value.replace(",","").replace(",","").replace(",",""));
//     var tax =  parseFloat(document.getElementById("txtUpdateTax").value);
//     totalTaxcontrol.value = (base * (tax/100)).toFixed(2).toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
// }); 

// $('#alert').fadeIn();     
//   setTimeout(function() {
//        $("#alert").fadeOut();           
//   },6000);

// $("#txtUpdateAmount").on({
// "focus": function(event) {
//     $(event.target).select();
// },
// "keyup": function(event) {
//     $(event.target).val(function(index, value) {
//     return value.toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
//     });
// }
// });

// $("#txtUpdateBase").on({
// "focus": function(event) {
//     $(event.target).select();
// },
// "keyup": function(event) {
//     $(event.target).val(function(index, value) {
//     return value.toString().replace(/(\d)(?:(?=\d+(?=[^\d.]))(?=(?:[0-9]{3})+\b)|(?=\d+(?=\.))(?=(?:[0-9]{3})+(?=\.)))/g, "$1,");
//     });
// }
// });