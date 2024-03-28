from django.db import models
from datetime import datetime
from adm.models.company import Company

# Create your models here.
class Retention(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'retention'
        verbose_name_plural = 'retentions'
        ordering = ['-number',]

    def __str__(self):
        return 'Hi'

    number = models.IntegerField(blank=False, null=False, verbose_name='Number')
    date = models.DateField(default=datetime.now, verbose_name='Date')
    document_type = models.CharField(max_length=2, blank=False, default='80')
    cuit = models.ForeignKey(Company,  db_column='cuit', on_delete=models.CASCADE)
    receipt_type = models.CharField(max_length=2, blank=False, default='99')
    letter = models.CharField(max_length=1, blank=True, null=True, default=' ')
    place_of_issue = models.CharField(max_length=4, blank=False, default='0001', verbose_name='Place Of Issue')
    number_receipt = models.CharField(max_length=8, blank=False, null=False, verbose_name='Number Receipt')
    amount = models.DecimalField(default=0.00, max_digits=15, decimal_places=2, blank=False, null=False, verbose_name='Amount')
    base_calculation = models.DecimalField(default=0.00, max_digits=15, decimal_places=2, blank=False, null=False, verbose_name='Base Calculation')
    tax = models.DecimalField(default=0.00, max_digits=6, decimal_places=3, blank=False, null=False, verbose_name='Tax')
    total_tax= models.DecimalField(default=0.00, max_digits=15, decimal_places=2, verbose_name='Total Tax')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=True)
    
    def record_retention(self):
        #TODO: debo definir el cero a la derecha en los numeros 
        # datos registrados en la BD para DATOS.TXT
        bd = [["20240326",80,20383473102,99,"A",1,505142,45235.04,'3.50',1583.23],
                ["20240326",80,20282237203,99,"A",1,505141,160748.61,'5.00',8037.43],
                ["20240326",80,30717645800,99,"A",1,505140,106859.88,'3.50',"3740.10"],
                ["20240326",80,30702355601,99,"A",1,505139,71652.88,'0.75',"537.40"],
                ["20240326",80,30708796065,99,"A",1,505137,495906.59,'2.50',12397.66],
                ["20240326",80,30714450928,99,"A",1,505136,'312650.00','1.25',3908.13],
                ["20240326",80,30707964053,99,"A",1,505134,'74646.00','0.25',933.08],
                ["20240325",80,30717027821,99,"A",1,505133,336296.40,'5.00',16814.82],
                ["20240323",80,30715422243,99,"A",1,505132,258677.30,'2.50',6466.93],
        ]

        # parametros de longitud DATOS.TXT
        long_fecha = 8
        long_tipodoc = 2
        long_doc = 11
        long_tipo_comp = 2
        long_letra = 1 
        long_cod_emis = 4
        long_numero = 8
        long_base_calc = 15
        long_porc_alic = 6
        long_mont_ret = 15
        long_total = 72

        list_datos = []

        for item in bd:
            list_datos.append(
                    get_record_value(str(item[0]),long_fecha)+
                    get_record_value(str(item[1]),long_tipodoc)+
                    get_record_value(str(item[2]),long_doc)+
                    get_record_value(str(item[3]),long_tipo_comp)+
                    get_record_value(str(item[4]),long_letra)+
                    get_record_value(str(item[5]),long_cod_emis)+
                    get_record_value(str(item[6]),long_numero)+
                    get_record_value(str(item[7]),long_base_calc)+
                    get_record_value(str(item[8]),long_porc_alic)+
                    get_record_value(str(item[9]),long_mont_ret)
            )

            

