document.addEventListener('DOMContentLoaded', function () {
  const modal = document.getElementById('updateRetention');
  if (!modal) return;

  const calculateTotal = function () {
    const base = Number.parseFloat(
      modal.querySelector('#txtUpdateBase').value.replace(/,/g, '')
    );
    const tax = Number.parseFloat(
      modal.querySelector('#txtUpdateTax').value.replace(/,/g, '')
    );
    const total = modal.querySelector('#txtUpdateTotal');

    total.value = Number.isFinite(base) && Number.isFinite(tax)
      ? ((base * tax) / 100).toFixed(2)
      : '';
  };

  const form = modal.querySelector('#form_retention_update');
  modal.addEventListener('show.bs.modal', function (event) {
    const button = event.relatedTarget;
    const data = button.dataset;

    form.action = `/adm/retention/update/${encodeURIComponent(data.year)}/${encodeURIComponent(data.number)}`;
    modal.querySelector('#txtUpdateNumber').value = data.number || '';
    modal.querySelector('#txtUpdateCuit').value = data.cuit || '';
    modal.querySelector('#txtUpdateCompany').value = data.company || '';
    modal.querySelector('#txtUpdateReceipt').value = data.receipt || '';
    modal.querySelector('#txtUpdateAmount').value = data.amount || '';
    modal.querySelector('#txtUpdateBase').value = data.base || '';
    modal.querySelector('#txtUpdateTax').value = data.tax || '';
    modal.querySelector('#txtUpdateTotal').value = data.total || '';
    calculateTotal();
  });

  modal.querySelector('#txtUpdateBase').addEventListener('input', calculateTotal);
});
