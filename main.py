from webscraping import WebScraping

def main():
    web_scraping = WebScraping()

    if not web_scraping.load_data():
        print("Nenhum dado carregado. Iniciando coleta de dados...")
        web_scraping.get_quotes()
        print("Os dados foram coletados com sucesso!")
        web_scraping.save_data()
    
    while True:
        print("\n" + "Web Scraping".center(46, "-"))
        print("1 - Coletar os dados do site")
        print("2 - Ver todos os autores")
        print("3 - Ver todas as citações de determinado autor")
        print("4 - Sair")

        option = input("Escolha uma opção: ")

        if option == "1":
            recollect = input("Deseja coletar os dados novamente? (1 - Sim, 2 - Não): ")
            if recollect == "1":
                print("Coletando dados do site...")
                web_scraping.get_quotes()
                print("Os dados foram coletados com sucesso!")
                web_scraping.save_data()
            else:
                print("Coleta abortada.")
            
        elif option == "2":
            author_list = web_scraping.get_author_list()
            if author_list:
                for i, author in enumerate(author_list, start=1):
                    print(f"{i} - {author}")
            else:
                print("Nenhum autor encontrado.")

        elif option == "3":
            try:
                author_option = int(input("Digite o número do autor: ")) - 1
                author_list = web_scraping.get_author_list()
                if 0 <= author_option < len(author_list):
                    author = author_list[author_option]
                    quotes = web_scraping.get_author_quotes(author)

                    if quotes:
                        print(f"Todas as citações de {author}:")
                        for quote in quotes:
                            print("-" * 80)
                            print(quote)
                    else:
                        print(f"Não há citações para o autor {author}.")
                else:
                    print("Autor não encontrado.")
            except ValueError:
                print("Por favor, insira um número válido.")
        
        elif option == "4":
            print("Saindo...")
            break

        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")

if __name__ == "__main__":
    main()
