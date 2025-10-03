import requests
from bs4 import BeautifulSoup
import json

class WebScraping:
    def __init__(self):
        self.base_url = "http://quotes.toscrape.com/page/{}/"
        self.authors = {}
        self.session = requests.Session()  # Usando uma sessão para reutilizar a conexão

    def size(self):
        return len(self.authors)

    def _scrape_quotes(self, quotes):
        """Extrai citações de uma lista de quotes."""
        for quote in quotes:
            text = quote.find('span', class_='text').text
            author = quote.find('small', class_='author').text

            if author not in self.authors:
                self.authors[author] = []
            self.authors[author].append(text)

    def _verify_response_status(self, response, page_num):
        """Verifica se a requisição foi bem-sucedida e processa a resposta."""
        if response.status_code == 200: 
            soup = BeautifulSoup(response.text, 'html.parser')
            quotes = soup.find_all('div', class_='quote')
            self._scrape_quotes(quotes)
        else:
            print(f"Erro ao acessar a página {page_num}. Status Code: {response.status_code}")

    def _scrape_page(self, page_num):
        """Faz o scraping de uma única página de citações."""
        url = self.base_url.format(page_num)
        response = self.session.get(url)  # Usando a sessão para reutilizar conexões
        self._verify_response_status(response, page_num)

    def _scrape_pages(self, max_pages):
        """Faz o scraping de múltiplas páginas de citações."""
        self.authors = {}  # Limpa os dados anteriores
        for page_num in range(1, max_pages + 1):
            print(f"Coletando dados da página {page_num}/{max_pages}...")
            self._scrape_page(page_num)

    def get_quotes(self, max_pages=10):
        """Inicia o processo de coleta de citações de várias páginas."""
        self._scrape_pages(max_pages)

    def get_author_list(self):
        """Retorna a lista de autores ordenada alfabeticamente."""
        return sorted(self.authors.keys())

    def get_author_quotes(self, author):
        """Retorna todas as citações de um autor específico."""
        return self.authors.get(author, [])

    def save_data(self, filename='quotes_data.json'):
        """Salva os dados coletados em um arquivo JSON."""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.authors, f, ensure_ascii=False, indent=4)
            print(f"Dados salvos com sucesso em '{filename}'!")
        except Exception as e:
            print(f"Erro ao salvar os dados: {e}")

    def load_data(self, filename='quotes_data.json'):
        """Carrega os dados do arquivo JSON, se ele existir."""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.authors = json.load(f)
            return True
        except FileNotFoundError:
            return False
        except json.JSONDecodeError:
            print("Erro ao decodificar os dados JSON. O arquivo pode estar corrompido.")
            return False
        except Exception as e:
            print(f"Erro ao carregar os dados: {e}")
            return False
