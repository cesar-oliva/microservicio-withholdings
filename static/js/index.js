let dataTable
let dataTableIsInitiallized = false

new DataTable('#datatable');

const dataTableOptions= {
    columnDefs:[
        {className:'centered', targets:[0,1,2,3,4,5,6]},
        {orderable:false, targets:[1,2,3]},
        {serachable:false, targets:[0,1,2]}
    ]
};

const initDataTable = async () => {
    if(dataTableIsInitiallized){
        dataTable.destroy();
    }

    dataTableIsInitiallized=true;
}



