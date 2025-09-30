class Jogo:
    #Representa um jogo com código, nome, plataforma e preço.
    def __init__(self, codigo: int, nome: str, plataforma: str, preco: float):
        # O 'codigo' será usado como a chave no HashMap (dicionário)
        self.codigo = codigo 
        self.nome = nome
        self.plataforma = plataforma
        self.preco = preco

    def __str__(self):
    #Retorna uma representação do objeto Jogo.
        return (f"Código: {self.codigo}\n"
                f"Nome: {self.nome}\n"
                f"Plataforma: {self.plataforma}\n"
                f"Preço: R${self.preco:.2f}")

    # Método para formatar a linha para a listagem
    def formatar_para_lista(self):
        return f"ID: {self.codigo} | Nome: {self.nome[:25].ljust(25)} | Plataforma: {self.plataforma[:10].ljust(10)} | Preço: R${self.preco:.2f}"
    

# O "HashMap" do Python: Chave (código) -> Valor (objeto Jogo)
cadastro_jogos = {}

def exibir_menu():
    """Exibe o menu de opções no console."""
    print("\n" + "=" * 12 + " Menu " + "=" * 12)
    print("1. Cadastrar jogo")
    print("2. Consultar jogo por código")
    print("3. Listar todos os jogos")
    print("4. Remover jogo")
    print("5. Atualizar preço")
    print("6. Sair")
    print("=" * 30)

# --- OPERAÇÕES CRUD ---

# 1. CREATE (Cadastrar Jogo)
def cadastrar_jogo():
    """Solicita os dados e cadastra um novo jogo."""
    try:
        codigo = int(input("Informe código (inteiro único): "))
    except ValueError:
        print("Erro: O código deve ser um número inteiro.")
        return

    # Regra: O código deve ser único (chave do HashMap)
    if codigo in cadastro_jogos:
        print(f"Erro: O código {codigo} já está cadastrado para o jogo '{cadastro_jogos[codigo].nome}'.")
        return

    nome = input("Informe nome: ")
    plataforma = input("Informe plataforma: ")
    
    try:
        preco = float(input("Informe preço (ex: 149.90): "))
    except ValueError:
        print("Erro: O preço deve ser um número válido.")
        return

    # Cria a instância da classe Jogo
    novo_jogo = Jogo(codigo, nome, plataforma, preco)
    
    # Armazena no dicionário usando o código como chave
    cadastro_jogos[codigo] = novo_jogo
    print(f"\nJogo '{nome}' cadastrado com sucesso!")

# 2. READ (Consultar Jogo por Código)
def consultar_jogo():
    """Busca e exibe os detalhes de um jogo pelo código."""
    try:
        codigo = int(input("Informe o código do jogo para consulta: "))
    except ValueError:
        print("Erro: O código deve ser um número inteiro.")
        return

    jogo = cadastro_jogos.get(codigo)
    
    if jogo:
        print("\n--- Dados do Jogo Encontrado ---")
        print(jogo) # Chama o método __str__ da classe Jogo
        print("--------------------------------")
    else:
        print(f"\nCódigo **{codigo}** não está cadastrado.")

# 3. READ (Listar Todos os Jogos)
def listar_todos_os_jogos():
    """Exibe todos os jogos cadastrados."""
    if not cadastro_jogos:
        print("\nNão há jogos cadastrados na loja.")
        return
        
    print("\n" + "=" * 10 + " JOGOS CADASTRADOS " + "=" * 10)
    for jogo in cadastro_jogos.values():
        print(jogo.formatar_para_lista())
    print("=" * 41)

# 4. DELETE (Remover Jogo)
def remover_jogo():
    """Remove um jogo do cadastro pelo código."""
    try:
        codigo = int(input("Informe o código do jogo para remover: "))
    except ValueError:
        print("Erro: O código deve ser um número inteiro.")
        return

    if codigo in cadastro_jogos:
        nome_removido = cadastro_jogos[codigo].nome
        # Remove a chave e o valor correspondente do dicionário
        del cadastro_jogos[codigo] 
        print(f"\nJogo '{nome_removido}' (Código: {codigo}) removido com sucesso!")
    else:
        print(f"\nErro: Código **{codigo}** não encontrado.")

# 5. UPDATE (Atualizar Preço)
def atualizar_preco():
    """Permite alterar o preço de um jogo existente."""
    try:
        codigo = int(input("Informe o código do jogo para atualizar o preço: "))
    except ValueError:
        print("Erro: O código deve ser um número inteiro.")
        return

    if codigo not in cadastro_jogos:
        print(f"\nErro: Código **{codigo}** não encontrado.")
        return

    try:
        novo_preco = float(input(f"Informe o NOVO preço para '{cadastro_jogos[codigo].nome}': R$"))
    except ValueError:
        print("Erro: O preço deve ser um número válido.")
        return
    
    # Altera o atributo 'preco' do objeto Jogo
    cadastro_jogos[codigo].preco = novo_preco
    print(f"\nPreço do jogo '{cadastro_jogos[codigo].nome}' (Código: {codigo}) atualizado para R${novo_preco:.2f} com sucesso!")

# --- LOOP PRINCIPAL DO PROGRAMA ---

def main():
    """Função principal que executa o menu interativo."""
    while True:
        exibir_menu()
        escolha = input("Escolha a opção (1-6): ")

        if escolha == '1':
            cadastrar_jogo()
        elif escolha == '2':
            consultar_jogo()
        elif escolha == '3':
            listar_todos_os_jogos()
        elif escolha == '4':
            remover_jogo()
        elif escolha == '5':
            atualizar_preco()
        elif escolha == '6':
            print("\nObrigado por usar o Sistema GameMania. Até mais!")
            break
        else:
            print("\nOpção inválida. Por favor, escolha um número entre 1 e 6.")

# Executa o programa
if __name__ == "__main__":
    main()