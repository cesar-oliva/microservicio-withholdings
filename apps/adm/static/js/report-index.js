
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
$('#datatable-retentions').DataTable({dataTableOptions});

/*Place the date on imput date*/
var dateControl = document.querySelector('#txtDate');
fecha = new Date();
dateControl.value = fecha.getFullYear() + "-" + ("0" + (fecha.getMonth() + 1)).slice(-2) + "-" + fecha.getDate();

function getNumber(){
    $('#tableBody_Retentions').on( 'click', '#btn-select', function () {
        var number = $(this).closest('tr').find('td:eq(1)').text();
        return parseInt(number);
    } );
}
/*Calculate the tax when adding the base*/
$("#txtBase").change(function(){
    var totalTaxontrol = document.querySelector('#txtTotal');
    var base =  parseFloat(document.getElementById("txtBase").value);
    var tax =  parseFloat(document.getElementById("txtTax").value);
    totalTaxontrol.value = base * (tax/100);
}); 


/*Get the value of a datatable*/
$('#tableBody_Retentions').on( 'click', '#btn-modal', function () {
    var cuit = $(this).closest('tr').find('td:eq(0)').text();
    var company = $(this).closest('tr').find('td:eq(1)').text();
    var tax = $(this).closest('tr').find('td:eq(3)').text();
    var address = $(this).closest('tr').find('td:eq(2)').text();
    $('#txtCuit').val(cuit);
    $('#txtCompany').val(company);
    $('#txtTax').val(tax);
    $('#txtAddress').val(address);
})

$ ('close').click();$('#exampleModal.close');

// This code empowers all input tags having a placeholder and data-slots attribute
document.addEventListener('DOMContentLoaded', () => {
    for (const el of document.querySelectorAll("[placeholder][data-slots]")) {
        const pattern = el.getAttribute("placeholder"),
            slots = new Set(el.dataset.slots || "_"),
            prev = (j => Array.from(pattern, (c,i) => slots.has(c)? j=i+1: j))(0),
            first = [...pattern].findIndex(c => slots.has(c)),
            accept = new RegExp(el.dataset.accept || "\\d", "g"),
            clean = input => {
                input = input.match(accept) || [];
                return Array.from(pattern, c =>
                    input[0] === c || slots.has(c) ? input.shift() || c : c
                );
            },
            format = () => {
                const [i, j] = [el.selectionStart, el.selectionEnd].map(i => {
                    i = clean(el.value.slice(0, i)).findIndex(c => slots.has(c));
                    return i<0? prev[prev.length-1]: back? prev[i-1] || first: i;
                });
                el.value = clean(el.value).join``;
                el.setSelectionRange(i, j);
                back = false;
            };
        let back = false;
        el.addEventListener("keydown", (e) => back = e.key === "Backspace");
        el.addEventListener("input", format);
        el.addEventListener("focus", format);
        el.addEventListener("blur", () => el.value === pattern && (el.value=""));
    }
});

/*Temporizador para alert*/
$('#alert').fadeIn();     
  setTimeout(function() {
       $("#alert").fadeOut();           
  },6000);