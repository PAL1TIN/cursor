import unittest
import os
import tempfile
from Contador import ContarPalavras


class TestContarPalavras(unittest.TestCase):
    """Testes para a classe ContarPalavras"""
    
    def setUp(self):
        """Configuração inicial para cada teste"""
        self.contador = ContarPalavras()
    
    def test_texto_simples(self):
        """Testa contagem em um texto simples"""
        texto = "Olá mundo Python"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 3)
    
    def test_texto_com_espacos_multiplos(self):
        """Testa contagem com múltiplos espaços"""
        texto = "Olá    mundo     Python"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 3)
    
    def test_texto_vazio(self):
        """Testa contagem em texto vazio"""
        texto = ""
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 0)
    
    def test_texto_apenas_espacos(self):
        """Testa contagem em texto com apenas espaços"""
        texto = "     "
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 0)
    
    def test_texto_com_pontuacao(self):
        """Testa contagem com pontuação"""
        texto = "Olá, mundo! Como você está?"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 5)
    
    def test_texto_com_numeros(self):
        """Testa contagem com números"""
        texto = "Tenho 3 gatos e 2 cachorros"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 6)
    
    def test_texto_maiusculas_minusculas(self):
        """Testa que maiúsculas e minúsculas são tratadas igualmente"""
        texto = "Olá MUNDO python"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 3)
    
    def test_texto_com_quebras_de_linha(self):
        """Testa contagem com quebras de linha"""
        texto = "Primeira linha\nSegunda linha\nTerceira linha"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 6)
    
    def test_texto_com_caracteres_especiais(self):
        """Testa contagem ignorando caracteres especiais"""
        texto = "Olá@mundo#Python$teste"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 4)
    
    def test_texto_com_acentos(self):
        """Testa contagem com palavras acentuadas"""
        texto = "Coração açúcar português"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 3)
    
    def test_texto_longo(self):
        """Testa contagem em um texto mais longo"""
        texto = "Este é um texto de exemplo para testar a função de contagem de palavras em uma cadeia de caracteres mais longa"
        resultado = self.contador.contar_palavras(texto)
        self.assertEqual(resultado, 21)
    
    def test_ler_arquivo_existente(self):
        """Testa leitura de arquivo existente"""
        # Cria um arquivo temporário
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', delete=False, suffix='.txt') as f:
            f.write("Olá mundo Python")
            caminho_temp = f.name
        
        try:
            texto = self.contador.ler_arquivo(caminho_temp)
            self.assertEqual(texto, "Olá mundo Python")
        finally:
            # Remove o arquivo temporário
            os.unlink(caminho_temp)
    
    def test_ler_arquivo_inexistente(self):
        """Testa leitura de arquivo inexistente"""
        with self.assertRaises(FileNotFoundError):
            self.contador.ler_arquivo("arquivo_que_nao_existe.txt")


if __name__ == '__main__':
    unittest.main()
