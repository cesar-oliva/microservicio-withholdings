(function () {
  function filterTable(form, value) {
    const table = document.querySelector(form.dataset.table);
    if (!table) return;

    if (window.jQuery && jQuery.fn.dataTable && jQuery.fn.dataTable.isDataTable(table)) {
      jQuery(table).DataTable().search(value).draw();
      return;
    }

    const query = value.trim().toLowerCase();
    table.querySelectorAll('tbody tr').forEach(function (row) {
      row.hidden = query && !row.textContent.toLowerCase().includes(query);
    });
  }

  function initialize() {
    document.querySelectorAll('.filter-toolbar').forEach(function (form) {
      const textInput = form.querySelector('input[name="q"]');
      if (textInput) {
        textInput.addEventListener('input', function () {
          filterTable(form, textInput.value);
        });
        textInput.addEventListener('keydown', function (event) {
          if (event.key === 'Enter') event.preventDefault();
        });
      }

      form.querySelectorAll('input[type="date"], select').forEach(function (input) {
        input.addEventListener('change', function () {
          form.submit();
        });
      });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initialize);
  } else {
    initialize();
  }
})();
