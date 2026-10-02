document.addEventListener('DOMContentLoaded', function () {
  const dateInput = document.getElementById('txtDate');
  if (dateInput && !dateInput.value) {
    dateInput.value = new Date().toISOString().slice(0, 10);
  }

  const createModal = document.getElementById('createRetention');
  if (createModal) {
    const updateRetentionTotal = function () {
      const base = Number.parseFloat(
        createModal.querySelector('#txtBase').value.replace(/,/g, '')
      );
      const tax = Number.parseFloat(
        createModal.querySelector('#txtTax').value.replace(/,/g, '')
      );
      const totalInput = createModal.querySelector('#txtTotal');

      totalInput.value = Number.isFinite(base) && Number.isFinite(tax)
        ? ((base * tax) / 100).toFixed(2)
        : '';
    };

    createModal.querySelector('#txtBase').addEventListener('input', updateRetentionTotal);
    createModal.addEventListener('show.bs.modal', function (event) {
      const data = event.relatedTarget.dataset;
      const dateInput = createModal.querySelector('#txtDate');
      if (dateInput && !dateInput.value) {
        dateInput.value = new Date().toISOString().slice(0, 10);
      }
      createModal.querySelector('#txtCuit').value = data.cuit || '';
      createModal.querySelector('#txtCompany').value = data.name || '';
      createModal.querySelector('#txtAddress').value = data.street || '';
      createModal.querySelector('#txtNumber').value = data.number || '';
      createModal.querySelector('#txtTax').value = data.tax || '';
      updateRetentionTotal();
    });
  }

  const modal = document.getElementById('updateCompany');
  if (!modal) return;

  const form = modal.querySelector('#form_company');
  modal.addEventListener('show.bs.modal', function (event) {
    const button = event.relatedTarget;
    const data = button.dataset;

    form.action = `/adm/company/update/${encodeURIComponent(data.cuit)}`;
    modal.querySelector('#txtUpdateCuit').value = data.cuit || '';
    modal.querySelector('#txtUpdateCondition').value = data.condition || '';
    modal.querySelector('#txtUpdateTax').value = data.tax || '';
    modal.querySelector('#txtUpdateName').value = data.name || '';
    modal.querySelector('#txtUpdateStreet').value = data.street || '';
    modal.querySelector('#txtUpdateNumber').value = data.number || '';
    modal.querySelector('#txtUpdateZip').value = data.zip || '';
    modal.querySelector('#txtUpdateTown').value = data.town || '';
    modal.querySelector('#txtUpdateState').value = data.state || '';
  });
});
