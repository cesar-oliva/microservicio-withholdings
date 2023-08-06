let dataTable;
let dataTableInitialized = false;

const dataTableOptions = {
    columnDefs: [
        {className: "centered", targets: [0,1,2,3,4,5,6,7,8]},
        {orderable: false, targets: [7,8]},
        {searchable: false, targets: [0,3]}
    ],
    pageLength: 20,
    destroy: true
};

const initDataTable = async () => {
    if(dataTableInitialized){
        dataTable.destroy();
    }
    await listRetentions();
    dataTable=$('#datatable-retentions').DataTable({dataTableOptions});
    dataTableInitialized = true;

};

const listRetentions = async() => {
    try {
        const response = await fetch('http://192.168.81.128:8084/adm/retencion/');
        const data = await response.json();

        let content = ``;
        data.retentions.forEach(element => {
            content+=`
                <tr>
                    <td>${element.number}</td>
                    <td>${element.date}</td>
                    <td>${element.id_company}</td>
                    <td>${element.receipt}</td>
                    <td>${element.amount}</td>
                    <td>${element.tax}</td>
                    <td>${element.total}</td>
                    <td>${element.tax}</td>
                    <td>
                        <button class='btn btn-sm btn-primary'><i class='fa-solid fa-pencil'></i></button>
                        <button class='btn btn-sm btn-danger'><i class='fa-solid fa-trash-can'></i></button>
                    </td>
                </tr>
            `;
        });
        tableBody_Retentions.innerHTML = content;
    }catch (ex){
        alert(ex);
    }
};

window.addEventListener('load', async () => {
    await initDataTable();
});

