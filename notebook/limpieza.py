import pandas as pd


def limpiar_simulacion(Dataframe):
    Dataframe_limpio = Dataframe.copy()

    #1. LIMPIAR ESPACIOS EN BLANCO EN COLUMNAS DE TEXTO 
    datos_texto = ['servicio','codigo']
    for columna in datos_texto:
        Dataframe_limpio[columna] = Dataframe_limpio[columna].astype('string').str.strip()

    #2. DEFINIR VALORES ESPERADOS 

    servicios_alidos = ["esterilizacion","corte uñas","vacunacion"]            
    Dataframe_limpio['servicio'] = Dataframe_limpio ['servicio'].where(
        Dataframe_limpio['servicio'].isin(servicios_alidos),
        pd.NA
    )   

    #3. CONVERTIR COLUMNAS NUMERICAS 
    Dataframe_limpio ['id'] = pd.to_numeric(Dataframe_limpio['id'])
    Dataframe_limpio ['costo'] = pd.to_numeric(Dataframe_limpio['costo'])

    #4. CONVERTIR COLUMNA EN FECHA VALIDA
    Dataframe_limpio ['fecha']= pd.to_datetime(Dataframe_limpio['fecha'])

    #5. REEMPLAZAR FECHAS NULAS POR FECHAS POR DEFECTO 

    fecha_defecto  = pd.to_datetime ('2026-01-01')
    Dataframe_limpio ['fecha'] = Dataframe_limpio['fecha'].fillna(fecha_defecto)

    #6. ELIMINAR FILAS QUE TRAEN DATOS OBLIGATORIOS VACIOS 

    columnas_obligatorias = ['id','servicio','costo','codigo'] 
    Dataframe_limpio = Dataframe_limpio.dropna(subset=columnas_obligatorias)

    #7. ELIMINAR VALORES INVALIDOS 
    Dataframe_limpio = Dataframe_limpio [Dataframe_limpio['costo'] >= 100000 ]
    Dataframe_limpio = Dataframe_limpio [Dataframe_limpio['id'] > 0 ]


    #8. ELIMINAR DATOS DUPLICADOS 

    Dataframe_limpio = Dataframe_limpio.drop_duplicates()

    return Dataframe_limpio                


