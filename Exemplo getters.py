class ContaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.__titular = titular
        self.__saldo =0.0
        self.set_saldo(saldo_inicial) # Já usa p setter!


        # --- Getter ---
    def get_saldo(self):
        return self.__saldo

    def get_titular(self):
        return self.__titular

        # --- Settercom validação  ---
    def set_saldo(self,valor):
        if valor >= 0:
                self.__saldo = valor
        else:
                print("Saldo não pode ser negativo. Operação ignorada.")

# Testando
conta = ContaBancaria("Raul", 500.0)
conta.set_saldo(-100)  # saldo não pode ser negativo
print(conta.get_saldo()) # 500.0 - valor original preservado
