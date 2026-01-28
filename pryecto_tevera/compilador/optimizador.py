def optimizar(eventos):
    # ejemplo: quitar pausas de 0 segundos
    return [e for e in eventos if e.dur > 0]
