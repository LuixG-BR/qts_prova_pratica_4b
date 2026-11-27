def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str) -> float :
    if dias_atraso <= 0:
        return 0.0
    
    if dias_atraso >= 1 and dias_atraso <= 7:
        return dias_atraso * 1.5
    elif dias_atraso > 7:
        return (dias_atraso * 3) + 5