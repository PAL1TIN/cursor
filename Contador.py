#Programa para contar palavras em um arquivo de texto
import re


class ContarPalavras:
    """Classe para contar palavras em arquivos de texto"""
    
    def ler_arquivo(self, caminho):
        """
        Lê o conteúdo de um arquivo de texto.
        
        Args:
            caminho (str): O caminho para o arquivo de texto
            
        Returns:
            str: O conteúdo do arquivo
            
        Raises:
            FileNotFoundError: Se o arquivo não for encontrado
        """
        try:
            with open(caminho, "r", encoding="utf-8") as f:
                conteudo = f.read()
            print(f"O arquivo {caminho} foi lido com sucesso.")
            return conteudo
        except FileNotFoundError:
            print(f"Arquivo não encontrado: {caminho}")
            raise
    
    def contar_palavras(self, texto):
        """
        Conta o número de palavras em uma cadeia de caracteres.
        
        Args:
            texto (str): A cadeia de caracteres a ser analisada
            
        Returns:
            int: O número total de palavras encontradas
        """
        palavras = re.findall(r'\w+', texto.lower())
        return len(palavras)


if __name__ == '__main__':
    #1. Peça ao usuario o caminho para um arquivo de texto
    #2. Leia o conteudo do arquivo
    contador = ContarPalavras()
    arquivo = input("Digite o caminho para o arquivo de texto: ")
    
    try:
        texto = contador.ler_arquivo(arquivo)
    except FileNotFoundError:
        exit(1)
    
    #3. Separe em palavras e conte o numero total de palavras
    total_palavras = contador.contar_palavras(texto)
    print(f"Total de palavras: {total_palavras}")



#4. conte o numero total de palavras




#5.(Opcional) Exibe as 10 palavras mais frequentes e sua contagem


