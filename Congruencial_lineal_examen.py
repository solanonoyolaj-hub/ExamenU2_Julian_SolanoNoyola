x, a, c, m, it = 7, 5, 3, 3400000, 50
print(f"Semilla inicial: {x}\n")
valores = [(x := (a * x + c) % m) for _ in range(it)]
print("\nSecuencia generada:", valores)

