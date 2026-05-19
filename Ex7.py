salario_atual = float (input (" DIgite seu salario: "))
Tempo_empresa = int (input (" DIgite seu tempo na empresa: "))

if Tempo_empresa<2:
    percentual = 0.05 
    print(" aumento de 5% " )
    
elif Tempo_empresa<5:
    percentual = 0.10
    print(" aumento de 10% " )
else:
    percentual = 0.15
    print(" aumento de  15%")
    
novo_salario =   salario_atual +(salario_atual * percentual)
print(f"O novo salário será de: R$ {novo_salario:.2f}")