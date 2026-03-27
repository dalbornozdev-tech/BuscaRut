from database import SqlServerDomain

db = SqlServerDomain(server="10.24.0.21", database="DMSMUCORP")
#db = SqlServerDomain(server="10.24.0.211111", database="DMSMUCORPPPPP")

def consultar_por_fecha_y_rut(fecha_evento, rut):
    db.connect()

    sql = """
        SELECT 
            FechaEvento,
            CENTALTA,
            NumCuenta,
            RUT,
            DV,
            Nombres,
            ApPaterno,
            FecApertura,
            FecVencEECC,
            DiasMoraRea,
            CupoNac,
            DeudaTotal,
            CicloFacturacion
        FROM DMSMUCORP.dbo.HIST_CUENTAS_NEXUSTC
        WHERE FechaEvento = ?
          AND RUT = ?
        ORDER BY FechaEvento
    """

    rows = db.execute_query(sql, (fecha_evento, rut))

    columnas = [
        "FechaEvento", "Centalta", "NumCuenta", "rut", "DV",
        "Nombres", "ApPaterno", "FecApertura", "FecVencEECC",
        "DiasMoraRea", "CupoNac", "DeudaTotal", "CicloFacturacion"
    ]

    resultados = [dict(zip(columnas, row)) for row in rows] if rows else []

    db.disconnect()
    return resultados

def consultar_por_fecha_y_num_cta(fecha_evento, num_cta): 
    db.connect()

    sql = """
        SELECT 
            FechaEvento,
            CENTALTA,
            NumCuenta,
            RUT,
            DV,
            Nombres,
            ApPaterno,
            FecApertura,
            FecVencEECC,
            DiasMoraRea,
            CupoNac,
            DeudaTotal,
            CicloFacturacion
        FROM DMSMUCORP.dbo.HIST_CUENTAS_NEXUSTC
        WHERE FechaEvento = ?
          AND NumCuenta = ?
        ORDER BY FechaEvento
    """

    rows = db.execute_query(sql, (fecha_evento, num_cta))

    columnas = [
        "FechaEvento", "Centalta", "NumCuenta", "rut", "DV",
        "Nombres", "ApPaterno", "FecApertura", "FecVencEECC",
        "DiasMoraRea", "CupoNac", "DeudaTotal", "CicloFacturacion"
    ]

    resultados = [dict(zip(columnas, row)) for row in rows] if rows else []

    db.disconnect()
    return resultados  

def valida_conexion():  
    try: 
        db.connect()
        return "CONECTADO A LA BD"
    except Exception as e: 
        return "NO CONECTADO A LA BD"
    


if __name__ == "__main__":
    dato_query=consultar_por_fecha_y_rut("2024-02-01",7142444) 
    if dato_query == []:
        print("lista vacia")
    else: 
        print(dato_query[0])