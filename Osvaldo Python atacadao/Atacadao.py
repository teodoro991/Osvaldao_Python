class Produto:
    def __init__(self, id_prod, nome, preco_varejo, preco_atacado, qtd_atacado, estoque):
        self.id = id_prod
        self.nome = nome
        self.preco_varejo = preco_varejo
        self.preco_atacado = preco_atacado
        self.qtd_atacado = qtd_atacado  # Quantidade mínima para preço de atacado
        self.estoque = estoque

    def reduzir_estoque(self, quantidade):
        if quantidade <= self.estoque:
            self.estoque -= quantidade
            return True
        return False


class SistemaAtacadao:
    def __init__(self):
        self.produtos = {}
        self.inicializar_estoque()

    def inicializar_estoque(self):
        # Cadastro inicial de produtos comuns em Terra Boa
        # Formato: Produto(id, nome, preco_varejo, preco_atacado, qtd_min_atacado, estoque_inicial)
        self.produtos[1] = Produto(1, "Arroz 5kg", 28.00, 24.50, 6, 100)
        self.produtos[2] = Produto(2, "Feijão Preto 1kg", 8.50, 7.20, 10, 150)
        self.produtos[3] = Produto(3, "Óleo de Soja 900ml", 6.80, 5.90, 12, 200)
        self.produtos[4] = Produto(4, "Leite Caixa 1L", 5.20, 4.60, 24, 500)

    def exibir_estoque(self):
        print("\n--- ESTOQUE ATACADÃO TERRA BOA ---")
        print(f"{'ID':<5} | {'Produto':<20} | {'Preço Varejo':<13} | {'Preço Atacado':<14} | {'Qtd Atacado':<12} | {'Estoque':<8}")
        print("-" * 80)
        for p in self.produtos.values():
            print(f"{p.id:<5} | {p.nome:<20} | R$ {p.preco_varejo:<10.2f} | R$ {p.preco_atacado:<11.2f} | Mín. {p.qtd_atacado:<6} | {p.estoque:<8}")
        print("-" * 80)

    def realizar_venda(self):
        carrinho = []
        total_venda = 0
        
        print("\n--- NOVA VENDA (CAIXA ABERTO) ---")
        while True:
            self.exibir_estoque()
            try:
                id_prod = int(input("Digite o ID do produto (ou 0 para fechar a venda): "))
                if id_prod == 0:
                    break
                
                if id_prod not in self.produtos:
                    print("❌ Produto não encontrado!")
                    continue
                
                prod = self.produtos[id_prod]
                qtd = int(input(f"Quantidade de '{prod.nome}': "))
                
                if qtd <= 0:
                    print("❌ Quantidade inválida!")
                    continue
                
                if qtd > prod.estoque:
                    print(f"❌ Estoque insuficiente! Temos apenas {prod.estoque} unidades.")
                    continue
                
                # Regra de negócio do Atacado: valida se atingiu a meta de atacado
                if qtd >= prod.qtd_atacado:
                    preco_aplicado = prod.preco_atacado
                    tipo_preco = "ATACADO"
                else:
                    preco_aplicado = prod.preco_varejo
                    tipo_preco = "VAREJO"
                
                subtotal = preco_aplicado * qtd
                prod.reduzir_estoque(qtd)
                
                carrinho.append({
                    "nome": prod.nome,
                    "qtd": qtd,
                    "preco_un": preco_aplicado,
                    "tipo": tipo_preco,
                    "subtotal": subtotal
                })
                
                print(f"✅ {qtd}x {prod.nome} adicionado ao carrinho ({tipo_preco})!")
                
            except ValueError:
                print("❌ Entrada inválida! Digite apenas números.")

        if carrinho:
            self.emitir_nota(carrinho)
        else:
            print("\n🛒 Venda cancelada (carrinho vazio).")

    def emitir_nota(self, carrinho):
        print("\n" + "="*50)
        print("          ATACADÃO TERRA BOA - PARANÁ         ")
        print("             CUPOM FISCAL SIMULADO            ")
        print("="*50)
        print(f"{'Item':<18} | {'Qtd':<4} | {'Preço Un.':<9} | {'Tipo':<7} | {'Subtotal':<9}")
        print("-" * 50)
        
        total = 0
        for item in carrinho:
            print(f"{item['nome']:<18} | {item['qtd']:<4} | R$ {item['preco_un']:<6.2f} | {item['tipo']:<7} | R$ {item['subtotal']:<7.2f}")
            total += item["subtotal"]
            
        print("-" * 50)
        print(f"TOTAL A PAGAR: R$ {total:.2f}")
        print("="*50)
        print("Obrigado pela preferência! Volte sempre a Terra Boa.")
        print("="*50 + "\n")


# --- Execução do Sistema ---
def menu():
    sistema = SistemaAtacadao()
    
    while True:
        print("=== SISTEMA GERENCIAL - ATACADÃO TERRA BOA ===")
        print("1. Ver Estoque")
        print("2. Nova Venda")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            sistema.exibir_estoque()
        elif opcao == "2":
            sistema.realizar_venda()
        elif opcao == "3":
            print("Encerrando o sistema... Até logo!")
            break
        else:
            print("Opção inválida!\n")

if __name__ == "__main__":
    menu()