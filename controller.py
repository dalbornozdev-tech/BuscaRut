from model import consultar_por_fecha_y_rut 
from model import consultar_por_fecha_y_num_cta

def get_accounts_by_fecha_rut(fecha_evento, rut):
    query =consultar_por_fecha_y_rut(fecha_evento, rut)
    if query == []:
        query = [{"rut":"rut no encontrado"}]
        return query
    return query

def get_num_cuentas_accounts_by_fecha(fecha_evento, num_cta): 
    query = consultar_por_fecha_y_num_cta(fecha_evento,num_cta)
    if query == []: 
        query = [{"NumCuenta":"NRO CUENTA NO EXISTE"}]
        return query
    return query
