def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str) -> float :
    LIMITE_ATRASO_LEVE = 7
    VALOR_DIARIA_LEVE = 1.50
    VALOR_DIARIA_GRAVE = 3.00
    TAXA_FIXA_GRAVE = 5.00

    if dias_atraso <= 0:
        return 0.0

    perfil = perfil_leitor.strip().lower() if perfil_leitor else ""

    if perfil == "professor":
        if dias_atraso >= 1 and dias_atraso <= LIMITE_ATRASO_LEVE:
            valor = (dias_atraso * VALOR_DIARIA_LEVE) * 0.5
    
        elif dias_atraso > LIMITE_ATRASO_LEVE:
            valor = ((dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE) * 0.5

    if perfil == "professor":
        if dias_atraso >= 1 and dias_atraso <= LIMITE_ATRASO_LEVE:
            valor = (dias_atraso * VALOR_DIARIA_LEVE) * 0.2
        
        elif dias_atraso > LIMITE_ATRASO_LEVE:
            valor = ((dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE) * 0.2

    else:
        if dias_atraso >= 1 and dias_atraso <= LIMITE_ATRASO_LEVE:
            valor = dias_atraso * VALOR_DIARIA_LEVE
             
        elif dias_atraso > LIMITE_ATRASO_LEVE:
            valor = (dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE

    if valor > 50.0:
        valor = 50.0

    return round(valor, 2)